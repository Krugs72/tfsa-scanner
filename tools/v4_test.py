"""v4 test: full scan, then show what the new rules changed."""
import sys
sys.path.insert(0, ".")
import pandas as pd, scanner, config
scanner.main(quick=False)
df = pd.read_csv("reports/latest.csv")
print("ROWS", len(df), "company data", scanner.INFO_STATS)
print("pick_ok", int(df.pick_ok.sum()), "| blocked by sales gate only:",
      int(((~df.growth_ok.astype(bool)) & df.is_stock.astype(bool)).sum()))
print("new one-off flag:", int(df.red_flags.fillna("").str.contains("flat/falling").sum()),
      list(df[df.red_flags.fillna("").str.contains("flat/falling")].ticker.head(15)))
print("EARLY signals:", list(df[df.signal.fillna("").str.startswith("EARLY")].ticker))
print("ENTRY signals:", list(df[df.signal.fillna("").str.contains("ENTRY")].ticker))
print("DCA zone:", list(df[df.dca_zone.astype(bool) & df.pick_ok.astype(bool)].ticker))
base = df[~df.ticker.isin(config.HOLDINGS) & df.is_stock.astype(bool) & df.pick_ok.astype(bool)
          & (df.buffett >= 6) & ~df.trend.astype(str).str.contains("Overheated")]
top = base[(base.passes >= 4) & (base.cowan >= 10)].sort_values(["passes", "total"], ascending=False)
print("TOP PICKS (v4 rules):")
print(top[["ticker", "total", "agree", "trend", "rev_growth", "signal"]].head(10).to_string())
# Would today's v3-only picks have passed?
for t in ["TRN", "HIG", "MWA", "ADMA", "SIG", "PHIN", "SBH", "MMS", "LRN", "FIX", "NVDA", "WDC", "PRG", "META"]:
    r = df[df.ticker == t]
    if len(r):
        r = r.iloc[0]
        print(f"  {t:5} pick_ok={r.pick_ok} growth_ok={r.growth_ok} sales={r.rev_growth} signal={r.signal} flags={r.red_flags}")
