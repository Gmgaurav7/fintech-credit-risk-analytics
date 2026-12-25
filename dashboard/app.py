import streamlit as st, pandas as pd, pathlib
root=pathlib.Path(__file__).resolve().parents[1]
st.title("Fintech Credit Risk Dashboard")
df=pd.read_csv(root/"data/clean/by_risk_tier.csv")
tier=st.selectbox("Risk tier",["All"]+df.risk_tier.tolist())
v=df if tier=="All" else df[df.risk_tier==tier]
c,d,e=v.customers.sum(),v.defaults.sum(),v.exposure.sum()
st.metric("Customers",f"{c:,}"); st.metric("Default rate",f"{100*d/c:.2f}%"); st.metric("Exposure NT$",f"{e:,.0f}")
st.bar_chart(df.set_index("risk_tier").default_rate_pct); st.dataframe(df)
