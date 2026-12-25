
"""Bronze->silver->gold ETL with DQ gates. Idempotent: overwrites gold tables in SQLite."""
import argparse, pathlib, sqlite3, json
import pandas as pd, numpy as np
ROOT=pathlib.Path(__file__).resolve().parents[1]
def run(inp,out):
    df=pd.read_csv(inp,header=1) if str(inp).endswith(".csv") else pd.read_excel(inp,header=1)
    df.columns=[c.strip() for c in df.columns]; df=df.rename(columns={"default payment next month":"default_next_month"})
    gates={"rows_30000":len(df)==30000,"unique_ids":df.ID.nunique()==len(df),"no_missing":int(df.isna().sum().sum())==0,
      "default_binary":set(df.default_next_month.unique())<= {0,1},"limit_positive":bool((df.LIMIT_BAL>0).all()),
      "age_range":bool(df.AGE.between(18,100).all())}
    assert all(gates.values()), gates
    df["utilisation"]=df.BILL_AMT1/df.LIMIT_BAL
    gold=df.groupby("PAY_0").agg(customers=("ID","count"),defaults=("default_next_month","sum")).reset_index()
    gold["default_rate_pct"]=(100*gold.defaults/gold.customers).round(2)
    con=sqlite3.connect(out); df.to_sql("silver_credit_clients",con,if_exists="replace",index=False)
    gold.to_sql("gold_default_by_delay",con,if_exists="replace",index=False)
    pd.DataFrame([{"gate":k,"passed":int(v)} for k,v in gates.items()]).to_sql("dq_audit",con,if_exists="replace",index=False)
    con.close(); print(json.dumps({"gates":gates,"gold_rows":len(gold)})); return gates
if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("--input",default=str(ROOT/"data/raw/default_credit_card_clients.csv"))
    ap.add_argument("--output",default=str(ROOT/"data/warehouse.db")); a=ap.parse_args(); run(a.input,a.output)
