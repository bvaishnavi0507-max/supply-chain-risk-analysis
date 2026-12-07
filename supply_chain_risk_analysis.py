"""
Supply Chain Risk Analysis
CODTECH Internship - Data Science & Analytics

Scores suppliers on delivery delays, delay severity, lead-time variability
and defect rate, and identifies high-risk suppliers, regions and causes.
"""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # save charts without opening a window
import matplotlib.pyplot as plt

OUT = "outputs"
os.makedirs(OUT, exist_ok=True)

# 1. Load data
df = pd.read_csv("supply_chain_data.csv", parse_dates=["order_date"])
df["month"] = df["order_date"].dt.to_period("M").astype(str)
df["delayed"] = (df["delay_days"] > 0).astype(int)
print("Orders loaded:", len(df))
print(f"Overall delay rate: {df['delayed'].mean() * 100:.1f}%")

# 2. Supplier-level metrics
sup = df.groupby(["supplier", "region", "category"]).agg(
    orders=("order_id", "count"),
    delay_rate=("delayed", "mean"),                 # share of late orders
    avg_delay_days=("delay_days", "mean"),          # severity of delays
    delay_std=("delay_days", "std"),                # variability / unpredictability
    defect_rate=("defective_units", "sum"),
    total_units=("quantity", "sum"),
    total_value=("order_value", "sum"),
).reset_index()
sup["defect_rate"] = sup["defect_rate"] / sup["total_units"]

# 3. Risk score (0-100): min-max scale each metric, then apply weights
def scale(s):
    return (s - s.min()) / (s.max() - s.min())

sup["risk_score"] = 100 * (
    0.40 * scale(sup["delay_rate"])
    + 0.25 * scale(sup["avg_delay_days"])
    + 0.15 * scale(sup["delay_std"])
    + 0.20 * scale(sup["defect_rate"])
)
sup["risk_level"] = pd.cut(sup["risk_score"], bins=[-1, 33, 66, 101],
                           labels=["Low", "Medium", "High"])
sup = sup.sort_values("risk_score", ascending=False).round(3)
sup.to_csv(f"{OUT}/supplier_risk_scores.csv", index=False)

# 4. Region, disruption cause and monthly summaries
region = df.groupby("region").agg(orders=("order_id", "count"),
                                  delay_rate=("delayed", "mean"),
                                  avg_delay_days=("delay_days", "mean")).round(3)
region.sort_values("delay_rate", ascending=False).to_csv(f"{OUT}/region_summary.csv")

causes = df[df["delayed"] == 1].groupby("disruption_cause").agg(
    delayed_orders=("order_id", "count"),
    total_delay_days=("delay_days", "sum")).sort_values("delayed_orders", ascending=False)
causes.to_csv(f"{OUT}/disruption_causes.csv")

monthly = df.groupby("month").agg(delay_rate=("delayed", "mean"),
                                  avg_delay_days=("delay_days", "mean")).round(3)
monthly.to_csv(f"{OUT}/monthly_delay_trend.csv")

# 5. Charts
colors = sup["risk_level"].map({"Low": "#54A24B", "Medium": "#F2B134", "High": "#E45756"})
plt.figure(figsize=(9, 6))
plt.barh(sup["supplier"][::-1], sup["risk_score"][::-1], color=colors[::-1])
plt.title("Supplier Risk Score (higher = riskier)")
plt.xlabel("Risk score (0-100)")
plt.tight_layout(); plt.savefig(f"{OUT}/supplier_risk_scores.png", dpi=150); plt.close()

plt.figure(figsize=(8, 5))
r = region.sort_values("delay_rate", ascending=False)
plt.bar(r.index, r["delay_rate"] * 100, color="#4C78A8")
plt.title("Delay Rate by Region")
plt.ylabel("Delayed orders (%)")
plt.xticks(rotation=20)
plt.tight_layout(); plt.savefig(f"{OUT}/delay_by_region.png", dpi=150); plt.close()

plt.figure(figsize=(8, 5))
plt.barh(causes.index[::-1], causes["delayed_orders"][::-1], color="#F58518")
plt.title("Disruption Causes (delayed orders)")
plt.xlabel("Number of delayed orders")
plt.tight_layout(); plt.savefig(f"{OUT}/disruption_causes.png", dpi=150); plt.close()

plt.figure(figsize=(9, 5))
plt.plot(monthly.index, monthly["delay_rate"] * 100, marker="o", color="#E45756")
plt.title("Monthly Delay Rate Trend")
plt.ylabel("Delayed orders (%)")
plt.xticks(rotation=45)
plt.tight_layout(); plt.savefig(f"{OUT}/monthly_delay_trend.png", dpi=150); plt.close()

# 6. Key insights
print("Top 3 riskiest suppliers:")
print(sup[["supplier", "region", "risk_score", "risk_level"]].head(3).to_string(index=False))
print("Riskiest region :", region["delay_rate"].idxmax())
print("Top cause       :", causes.index[0])
print("Charts and CSVs saved in the 'outputs' folder.")
