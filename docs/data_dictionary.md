# Data dictionary
|Field|Meaning|
|---|---|
|ID|Client id|
|LIMIT_BAL|Credit limit NT$|
|SEX|1 male, 2 female|
|EDUCATION|1 grad school,2 university,3 high school,4 other|
|MARRIAGE|1 married,2 single,3 other|
|AGE|Years|
|PAY_0,PAY_2..PAY_6|Repayment status Sep..Apr 2005: -1 pay duly,0 revolving,1..9 months delay|
|BILL_AMT1..6|Bill amount NT$ Sep..Apr|
|PAY_AMT1..6|Payment amount NT$ Sep..Apr|
|default_next_month|1 = default next month|
|utilisation|BILL_AMT1/LIMIT_BAL (derived)|
|risk_tier|Rule-based tier from delay+utilisation+low limit (derived, not a model)|
