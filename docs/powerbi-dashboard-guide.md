# Power BI guide
Pages: Executive KPIs, Risk Segmentation, Collections Watchlist, Data Quality.
DAX:
Default Rate % = DIVIDE(SUM(credit[default_next_month]),COUNTROWS(credit))
Exposure = SUM(credit[BILL_AMT1])
Defaulter Exposure = CALCULATE([Exposure],credit[default_next_month]=1)
Avg Utilisation = AVERAGE(credit[utilisation])
Slicers: risk_tier, limit_band, delay_band.
