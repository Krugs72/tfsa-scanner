"""Dec 27 audit fixes: check each one on real data."""
import sys, time
sys.path.insert(0, ".")
import pandas as pd, scanner, config

print("== 1) funds")
for t in ["CGL-C.TO", "FBTC.TO", "IBIT", "VEQT.TO"]:
    f = scanner.get_info(t)
    print(f"  {t}: has_data={scanner._has_data(f)} quoteType={f.get('quoteType')} is_fund={scanner.is_fund(f)} buffett={scanner.buffett(f)[0] if f else None}")
print("== 2) takeover check (should flag: PRG NXST ALSN KDP HNI RDN; should not: NVDA AVGO ATZ.TO)")
for t in ["PRG", "NXST", "ALSN", "KDP", "HNI", "RDN", "NVDA", "AVGO", "ATZ.TO"]:
    j, g = scanner.acquisition_check(t)
    flag = j is not None and j >= 0.10 and (g is None or g >= 0.30)
    print(f"  {t}: jump={None if j is None else round(j,3)} gw_growth={None if g is None else round(g,2)} -> {'FLAG' if flag else 'ok'}")
    time.sleep(0.5)
print("== 3) profit bigger than sales")
for t in ["FCR-UN.TO", "META", "GEN"]:
    f = scanner.get_info(t)
    print(f"  {t}: profitMargins={f.get('profitMargins')} earningsQG={f.get('earningsQuarterlyGrowth')} revG={f.get('revenueGrowth')}")
print("== 6) Graham negative equity / 7) loss-makers")
for t in ["MTCH", "MSTR", "IONQ", "OKLO"]:
    f = scanner.get_info(t)
    print(f"  {t}: P/B={f.get('priceToBook')} tPE={f.get('trailingPE')} fPE={f.get('forwardPE')} NI={f.get('netIncomeToCommon')} loss={scanner.loss_maker(f)} graham={scanner.graham(f)} lynch={scanner.lynch(f)[0]}")
print("== 8) holiday week")
idx = pd.to_datetime(["2026-12-14", "2026-12-21"])
s = pd.Series([1.0, 1.0], index=idx)
print("  Dec 21 week in progress now? (should be False after Thu Dec 24 21:00 UTC):", scanner.week_in_progress(s))
print("== 4) CDR map", len(config.CDR_MAP), "NVDA->", config.CDR_MAP.get("NVDA"), "FI->", config.CDR_MAP.get("FI"))
print("== quick scan")
scanner.main(quick=True)
df = pd.read_csv("reports/latest.csv")
for t in ["CGL-C.TO", "FBTC.TO", "MSTR", "IBIT"]:
    r = df[df.ticker == t]
    if len(r):
        r = r.iloc[0]; print(f"  {t}: signal={r.signal} verdict={r.verdict} total={r.total} is_stock={r.is_stock}")
print("QUICK SCAN OK")
