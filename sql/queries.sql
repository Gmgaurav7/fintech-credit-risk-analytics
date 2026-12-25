
-- PostgreSQL. Table credit_clients loaded from UCI file (raw not committed).
-- KPI reconciliation (must match Python kpi_summary.json)
SELECT COUNT(*) customers, SUM(default_next_month) defaults,
 ROUND(100.0*AVG(default_next_month),2) default_rate_pct,
 SUM(limit_bal) total_limit_ntd, SUM(bill_amt1) total_bill_amt1_ntd,
 SUM(bill_amt1) FILTER (WHERE default_next_month=1) defaulter_exposure_ntd
FROM credit_clients;
-- Default by repayment delay
SELECT pay_0, COUNT(*) customers, ROUND(100.0*AVG(default_next_month),2) default_rate_pct
FROM credit_clients GROUP BY pay_0 ORDER BY pay_0;
-- Default by limit band
SELECT CASE WHEN limit_bal<=50000 THEN '<=50k' WHEN limit_bal<=100000 THEN '50-100k'
 WHEN limit_bal<=200000 THEN '100-200k' WHEN limit_bal<=300000 THEN '200-300k' ELSE '>300k' END limit_band,
 COUNT(*) customers, ROUND(100.0*AVG(default_next_month),2) default_rate_pct, SUM(bill_amt1) exposure
FROM credit_clients GROUP BY 1 ORDER BY MIN(limit_bal);
-- Utilisation bands
SELECT CASE WHEN bill_amt1*1.0/limit_bal<=0 THEN '<=0' WHEN bill_amt1*1.0/limit_bal<=.3 THEN '0-30%'
 WHEN bill_amt1*1.0/limit_bal<=.6 THEN '30-60%' WHEN bill_amt1*1.0/limit_bal<=.9 THEN '60-90%'
 WHEN bill_amt1*1.0/limit_bal<=1 THEN '90-100%' ELSE '>100%' END util_band,
 COUNT(*) customers, ROUND(100.0*AVG(default_next_month),2) default_rate_pct
FROM credit_clients GROUP BY 1;
-- High-risk watchlist: 2m+ delay and >90% utilisation
SELECT id, limit_bal, bill_amt1, pay_0, ROUND(100.0*bill_amt1/limit_bal,1) utilisation_pct
FROM credit_clients WHERE pay_0>=2 AND bill_amt1>0.9*limit_bal ORDER BY bill_amt1 DESC LIMIT 100;
