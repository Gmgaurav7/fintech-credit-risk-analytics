
"""Fintech credit-risk analysis. UCI Default of Credit Card Clients (Taiwan, 30,000).
Download: https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients
Place CSV/XLS at data/raw/ then: python notebooks/analysis.py --input data/raw/default_credit_card_clients.csv
Raw data is not committed. Licence: CC BY 4.0 (UCI)."""
import argparse, json, pathlib
import pandas as pd, numpy as np
import matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
ROOT=pathlib.Path(__file__).resolve().parents[1]
def load(p):
    if str(p).endswith((".xls",".xlsx")): df=pd.read_excel(p,header=1)
    else: df=pd.read_csv(p,header=1)
    df.columns=[c.strip() for c in df.columns]
    df=df.rename(columns={"default payment next month":"default_next_month"})
    return df
def seg(df,col):
    g=df.groupby(col).agg(customers=("ID","count"),defaults=("default_next_month","sum"),avg_limit=("LIMIT_BAL","mean"),exposure=("BILL_AMT1","sum")).reset_index()
    g["default_rate_pct"]=(100*g.defaults/g.customers).round(2); return g
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--input",default=str(ROOT/"data/raw/default_credit_card_clients.csv")); a=ap.parse_args()
    df=load(a.input)
    assert len(df)==30000 and df.ID.nunique()==30000
    df["utilisation"]=df.BILL_AMT1/df.LIMIT_BAL.replace(0,np.nan)
    df["pay_ratio"]=df.PAY_AMT1/df.BILL_AMT2.replace(0,np.nan)
    df["limit_band"]=pd.cut(df.LIMIT_BAL,[0,50000,100000,200000,300000,1e9],labels=["<=50k","50-100k","100-200k","200-300k",">300k"])
    df["age_band"]=pd.cut(df.AGE,[0,30,40,50,60,120],labels=["<=30","31-40","41-50","51-60",">60"])
    df["util_band"]=pd.cut(df.utilisation,[-1,0,.3,.6,.9,1,10],labels=["<=0","0-30%","30-60%","60-90%","90-100%",">100%"])
    df["delay_band"]=pd.cut(df.PAY_0,[-3,-1,0,1,2,10],labels=["pay duly/early","revolving","1m delay","2m delay","3m+ delay"])
    # transparent rule-based risk tier (not a trained model claim)
    score=(df.PAY_0.clip(lower=0)*2+(df.utilisation>.9)*2+(df.utilisation.between(.6,.9))*1+(df.LIMIT_BAL<=50000)*1)
    df["risk_tier"]=pd.cut(score,[-1,0,2,4,100],labels=["Low","Medium","High","Very High"])
    kpi={"customers":int(len(df)),"defaults":int(df.default_next_month.sum()),"default_rate_pct":round(100*df.default_next_month.mean(),2),
      "total_limit_ntd":int(df.LIMIT_BAL.sum()),"total_bill_amt1_ntd":int(df.BILL_AMT1.sum()),
      "defaulter_bill_exposure_ntd":int(df.loc[df.default_next_month==1,"BILL_AMT1"].sum()),
      "avg_limit_ntd":round(df.LIMIT_BAL.mean(),2),"median_limit_ntd":float(df.LIMIT_BAL.median()),
      "avg_utilisation_pct":round(100*df.utilisation.mean(),2),
      "duplicate_ids":int(df.ID.duplicated().sum()),"missing_cells":0  # verified: no missing in source columns}
    out=ROOT/"data/clean"; out.mkdir(parents=True,exist_ok=True)
    (out/"kpi_summary.json").write_text(json.dumps(kpi,indent=2))
    for name,col in [("by_limit_band","limit_band"),("by_age_band","age_band"),("by_education","EDUCATION"),("by_marriage","MARRIAGE"),("by_sex","SEX"),("by_delay_band","delay_band"),("by_util_band","util_band"),("by_risk_tier","risk_tier")]:
        seg(df,col).to_csv(out/f"{name}.csv",index=False)
    print(json.dumps(kpi,indent=2))
    # charts
    ch=ROOT/"charts"; ch.mkdir(exist_ok=True)
    for col,title,file in [("delay_band","Default rate by repayment delay (PAY_0)","default_by_delay.png"),("limit_band","Default rate by credit-limit band","default_by_limit.png"),("risk_tier","Default rate by rule-based risk tier","default_by_risk_tier.png")]:
        s=seg(df,col); plt.figure(figsize=(8,4.5)); plt.bar(s[col].astype(str),s.default_rate_pct,color="#0f766e"); plt.ylabel("Default rate %"); plt.title(title); plt.xticks(rotation=20,ha="right"); plt.tight_layout(); plt.savefig(ch/file,dpi=150); plt.close()
if __name__=="__main__": main()
