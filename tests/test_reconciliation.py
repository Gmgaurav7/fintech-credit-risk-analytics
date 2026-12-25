
import csv, json, pathlib, sqlite3, sys
ROOT=pathlib.Path(__file__).resolve().parents[1]
def test_segments_reconcile():
    k=json.loads((ROOT/"data/clean/kpi_summary.json").read_text())
    rows=list(csv.DictReader(open(ROOT/"data/clean/by_risk_tier.csv")))
    assert sum(int(r["customers"]) for r in rows)==k["customers"]==30000
    assert sum(int(r["defaults"]) for r in rows)==k["defaults"]==6636
    assert k["default_rate_pct"]==22.12
if __name__=="__main__": test_segments_reconcile(); print("tests passed")
