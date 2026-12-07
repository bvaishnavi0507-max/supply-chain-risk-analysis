# Supply Chain Risk Analysis

**CODTECH Internship — Data Science & Analytics**

## Project details

- Intern ID: `ADD YOUR INTERN ID`
- Full name: Vaishnavi B
- Internship duration: `ADD NUMBER OF WEEKS`
- Project name: Supply Chain Risk Analysis

## Project scope

Analyze purchase-order data to identify supply chain risks: which suppliers, regions and disruption causes lead to late deliveries and quality problems, and how delays change over time.

## Dataset

`supply_chain_data.csv` contains 4,000 sample purchase orders from 12 suppliers across 6 regions, with these columns: `order_id`, `order_date`, `supplier`, `region`, `category`, `promised_days`, `actual_days`, `delay_days`, `quantity`, `defective_units`, `order_value`, `disruption_cause`.

## Methodology

1. Load the data and flag delayed orders (`delay_days > 0`).
2. Calculate supplier metrics: delay rate, average delay, delay variability and defect rate.
3. Build a weighted **risk score (0–100)**: delay rate 40%, average delay 25%, defect rate 20%, delay variability 15%. Each metric is min-max scaled before weighting.
4. Classify suppliers as Low (0–33), Medium (34–66) or High (67–100) risk.
5. Summarize delays by region, disruption cause and month, and visualize the results.

## Key findings

- Overall delay rate: **30.8%** of orders arrived late.
- **High-risk suppliers:** Kilimanjaro Agro (96.5), Cobalt Electronics (94.0), Jaguar Foods (90.6) and BlueSky Plastics (71.0).
- **Riskiest regions:** Africa (51.7% delayed) and South America (49.7%); Europe is the most reliable (16.1%).
- **Top disruption causes:** Customs Delay and Supplier Capacity (217 delayed orders each), followed by Transport Breakdown.
- Delays peak in **November 2025 (35.5%)**, consistent with peak-season congestion.
- Recommendation: diversify sourcing away from high-risk suppliers, build buffer stock for Food & Beverage and Electronics, and add lead-time buffers for customs-heavy routes.

## Project structure

```
├── supply_chain_risk_analysis.py
├── supply_chain_data.csv
├── requirements.txt
├── README.md
└── outputs/
    ├── supplier_risk_scores.png
    ├── delay_by_region.png
    ├── disruption_causes.png
    ├── monthly_delay_trend.png
    ├── supplier_risk_scores.csv
    ├── region_summary.csv
    ├── disruption_causes.csv
    └── monthly_delay_trend.csv
```

## How to run

```
pip install -r requirements.txt
python supply_chain_risk_analysis.py
```

Charts and tables are saved in the `outputs/` folder.

## Tools used

Python, pandas, matplotlib
