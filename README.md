# Customer Churn Analysis | Python, Power BI

Analysis of customer churn on the IBM Telco customer dataset, with a 3-page Power BI dashboard covering churn overview, churn drivers and revenue.

## Dataset
- IBM Telco Customer Churn dataset (public sample dataset)
- About 7,000 customers

## Tools Used
- Python (pandas): data cleaning and analysis
- Power BI: KPI cards, charts and slicers

## What I Did
- Cleaned the data in Python: converted the TotalCharges column to numeric and handled the blank values (new customers with zero tenure).
- Created tenure groups (0-12, 13-24, 25-48, 49-72 months) to compare churn by customer lifetime.
- Calculated churn rate across contract type, internet service, payment method, tech support, online security and more.
- Built a 3-page Power BI dashboard: churn overview, churn drivers and revenue analysis.

## Key Findings
- Overall churn rate is 26.5% (about 1 in 4 customers).
- Month-to-month contracts churn at 42.7%, compared to 11.3% for one-year and 2.8% for two-year contracts.
- Customers with under 12 months of tenure churn the most (about 48%).
- Fiber optic customers churn at 41.9%, compared to 19% for DSL.
- Electronic check users churn the most (about 45%).

## Files
- `main.py`: Python cleaning and analysis script
- `Telco-Customer-Churn.csv`: original dataset
- `cleaned_customer_churn.csv`: cleaned dataset used in Power BI
- `customer.pbix`: Power BI dashboard file

## Dashboard Preview
### Churn Overview
![Churn Overview](churn_overview.png)

### Churn Drivers
![Churn Drivers](churn_drivers.png)

### Revenue Analysis
![Revenue Analysis](revenue_analysis.png)
