"""Dec 29 audit fixes 2: full scan, then compare test tickers with the Dec 29 scan."""
import sys, shutil
sys.path.insert(0, ".")
import pandas as pd, scanner
shutil.copy("reports/latest.csv", "/tmp/before.csv")
print("direct checks:")
for t in ["META", "GEN", "JBL"]:
    print(f"  op_income_growth {t}:", scanner.op_income_growth(t))
for t in ["RDN"]:
    print("  acquisition_check RDN:", scanner.acquisition_check(t))
scanner.main(quick=False)
b = pd.read_csv("/tmp/before.csv").set_index("ticker")
a = pd.read_csv("reports/latest.csv").set_index("ticker")
cols = ["total", "growth", "growth_score", "pick_ok", "signal", "red_flags", "gw_jump", "op_growth"]
for t in ["RDN", "PWR", "KDP", "HNI", "ANET", "NTAP", "CVNA", "APH", "META", "GEN", "NVDA", "AVGO", "ATZ.TO", "JBL"]:
    for lab, d in (("before", b), ("after", a)):
        if t in d.index:
            r = d.loc[t]
            print(f"  {t:7} {lab:6} " + " | ".join(f"{c}={r.get(c)}" for c in cols if c in d.columns))
    print()
print("pick_ok count before/after:", int(b.pick_ok.sum()), int(a.pick_ok.sum()))
print("AUDIT2 DONE")
