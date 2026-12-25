# Fintech Credit Risk Analytics
End-to-end Business Analytics project on real public credit-card default data.
![Python](https://img.shields.io/badge/Python-pandas-blue) ![SQL](https://img.shields.io/badge/SQL-PostgreSQL-blue)
## Dataset
UCI Machine Learning Repository — Default of Credit Card Clients, Taiwan, 30,000 clients, Apr–Sep 2005 billing/repayment history. Licence CC BY 4.0. Download: https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients — raw data not committed; place file in `data/raw/`.
> Honest scope: public research dataset, not live bank data, not Indian portfolio. Findings are descriptive; risk tier is transparent rule-based, not a validated credit model. Do not use for lending decisions.
## Key findings
- Default rate **22.12%** (6,636/30,000); defaulter bill exposure **NT$321.9M** of NT$1,536.7M billed.
- Repayment delay dominates: 2-month delay **69.14%** default vs 12.81% revolving.
- Low limit (<=NT$50k) **31.79%** vs >300k **13.26%**.
- Rule-based Very High tier: 2,721 customers, **66.01%** default vs Low 11.71%.
- Average utilisation 42.38%; >100% utilisation 30.07% default.
## Reproduce
```bash
pip install -r requirements.txt
python notebooks/analysis.py --input data/raw/default_credit_card_clients.csv
python pipeline/etl.py --input data/raw/default_credit_card_clients.csv
streamlit run dashboard/app.py
```
SQL in `sql/queries.sql` (PostgreSQL) reconciles to Python KPIs.
## Structure
notebooks/ sql/ data/clean/ charts/ report/ docs/ dashboard/ pipeline/ tests/
