"""
Edit this file to change what the scanner looks at.
Tickers use Yahoo Finance format: Canadian stocks end in .TO (TSX) or .V (Venture).
"""

# What you own right now. These always show at the top of the report.
HOLDINGS = ["VEQT.TO", "VFV.TO", "XDIV.TO", "FBTC.TO", "MSTR", "INFQ", "IMSR", "CCO.TO", "CGL-C.TO"]  # MSTR held as Cboe Canada CDR (FHSA); trend uses US MSTR. Dec 27, 2026: added FBTC (Fidelity Bitcoin ETF, ~27-40% of TFSA) and VFV; CCO/CGL.C stay until Langley confirms they are sold

# Extra names to always include (on top of the S&P 500 + TSX Composite scan)
WATCHLIST = [
    "SLV", "PSLV.TO", "GLD", "WPM.TO", "PAAS.TO",      # silver / gold
    "CCJ", "NXE.TO", "OKLO", "SMR", "BWXT",            # nuclear / uranium
    "IONQ", "RGTI", "QBTS",                            # quantum
    "IBIT", "COIN",                                    # bitcoin-related
    "TSLA", "SPCX", "NVDA", "GOOGL",                   # Langley's close watch (Nov 23, 2026)
]

# Scan S&P 500 + TSX Composite + S&P 400 + S&P 600 (~1,700 stocks, ~30-40 min on GitHub)
SCAN_UNIVERSE = True

# Benchmark for "is this stock beating the market" (O'Neil relative strength)
BENCHMARK = "SPY"

# Reddit communities to scan for chatter
SUBREDDITS = ["stocks", "investing", "CanadianInvestor", "wallstreetbets",
              "Silverbugs", "UraniumSqueeze", "Bitcoin"]

# Bitcoin-linked names also get crypto Reddit + crypto mood
CRYPTO_LINKED = ["MSTR", "COIN", "MARA", "RIOT", "HUT.TO", "BITF.TO"]
CRYPTO_SUBREDDITS = ["Bitcoin", "CryptoCurrency", "MSTR", "BitcoinMarkets"]

# How many top-scoring new ideas get the slower news + Reddit check
SENTIMENT_TOP_N = 25
# How many top picks to list in the report
REPORT_TOP_N = 30

# --- Cowan trend rules ---
BAND_FAST = 20          # 20-week simple moving average
BAND_SLOW = 21          # 21-week exponential moving average
LONG_MA_WEEKS = 40      # ~200-day moving average
BUBBLE_EXTENSION = 0.40 # 40%+ above 20-week = overheated
RECLAIM_WEEKS = 3       # "just reclaimed the band" window

# --- Buffett rules ---
MAX_PE = 25
MIN_ROE = 0.15
MAX_DEBT_TO_EQUITY = 1.0
MIN_PROFIT_MARGIN = 0.10

# --- Lynch rule ---
GOOD_PEG = 1.0          # growth at a reasonable price

# --- O'Neil rules ---
MIN_EPS_GROWTH = 0.25   # quarterly earnings up 25%+ vs last year
MIN_SALES_GROWTH = 0.20
NEAR_HIGH = 0.15        # within 15% of 52-week high

# A stock "passes" an investor's rules at this many points out of 20
PASS_MARK = 14

REPORT_DIR = "reports"

# --- Canadian / no-FX-fee options ---
# Wealthsimple charges 1.5% to convert CAD<->USD on every US trade (CAD account).
# Canadian-listed stocks (.TO/.V) and CDRs (CAD-hedged US stocks on Cboe Canada) avoid it.
# US ticker -> Cboe Canada CDR ticker (from CIBC/BMO CDR announcements; check
# cboe.com/listings/ca/cdr for the full, current list and add more here).
# CIBC CDRs (CAD-hedged, no FX fee), US/Yahoo ticker -> CDR ticker. Rebuilt Dec 27, 2026 from CIBC's
# CDR summary (cdr.cibc.com, ~140 listings); audit found 96 US names missing (NVDA, META, AVGO...).
CDR_MAP = {
    "AAPL": "AAPL", "ABBV": "ABBV", "ABNB": "ABNB", "ABT": "ABT", "ADBE": "ADBE", "AMAT": "AMAT",
    "AMD": "AMD", "AMGN": "AMGN", "AMZN": "AMZN", "ANET": "ANET", "APH": "APH", "ASML": "ASML",
    "AVGO": "AVGO", "AXP": "AXP", "AZO": "AZO", "BA": "BA", "BAC": "BOFA", "BE": "BE",
    "BKNG": "BKNG", "BLK": "BLK", "BMY": "BMY", "BRK-B": "BRK", "BX": "BX", "C": "CITI",
    "CAT": "CATR", "CEG": "CEGS", "CMG": "CMGS", "COHR": "COHR", "COIN": "COIN", "COST": "COST",
    "CRM": "CRM", "CRWD": "CRWD", "CRWV": "CRWV", "CSCO": "CSCO", "CVS": "CVS", "CVX": "CVX",
    "DDOG": "DDOG", "DE": "DEER", "DELL": "DELL", "DHI": "DHI", "DIS": "DIS", "F": "F",
    "FCX": "FCXS", "FI": "FISV", "FISV": "FISV", "FTNT": "FTNT", "GE": "GE", "GEV": "GEV",
    "GILD": "GILD", "GOOG": "GOOG", "GOOGL": "GOOG", "GS": "GS", "HD": "HD", "HON": "HON",
    "HOOD": "HOOD", "IBM": "IBM", "INTC": "INTC", "INTU": "INTU", "ISRG": "ISRG", "JNJ": "JNJ",
    "JPM": "JPM", "KKR": "KKR", "KLAC": "KLAC", "KO": "COLA", "LITE": "LUME", "LLY": "LLY",
    "LMT": "LMT", "LRCX": "LRCX", "LULU": "LULU", "MA": "MA", "MCD": "MCD", "META": "META",
    "MMM": "MMMM", "MRK": "MRK", "MRVL": "MRV", "MS": "MS", "MSFT": "MSFT", "MSTR": "MSTR",
    "MU": "MU", "NBIS": "NBIS", "NEE": "NEE", "NFLX": "NFLX", "NKE": "NKE", "NOC": "NOC",
    "NOW": "NOWS", "NVDA": "NVDA", "NVO": "NOVO", "NVS": "NVS", "ORCL": "ORAC", "OXY": "OXY",
    "PANW": "PANW", "PEP": "PEP", "PFE": "PFE", "PG": "PG", "PLTR": "PLTR", "PM": "ZYNS",
    "PWR": "PWRS", "PYPL": "PYPL", "QCOM": "QCOM", "RDDT": "RDDT", "RKLB": "RKLB", "RTX": "RTX",
    "SBUX": "SBUX", "SCHW": "SCHW", "SMCI": "SMCI", "SNDK": "SNDK", "SNOW": "SNOW", "SNY": "SNY",
    "SPCX": "SPCX", "SPGI": "SPGI", "STZ": "STZ", "SYK": "SYK", "TJX": "TJX", "TMO": "TMO",
    "TMUS": "TMUS", "TSLA": "TSLA", "TXN": "TXN", "UBER": "UBER", "UNH": "UNH", "UNP": "UNP",
    "UPS": "UPS", "V": "VISA", "VLO": "VLO", "VRT": "VRT", "VZ": "VZ", "WDC": "WDC",
    "WFC": "WFCS", "WM": "WAST", "WMT": "WMT", "XOM": "XOM",
}

# --- Signals ---
# ENTRY SIGNAL: passes this many investors' rules, trend is up (not overheated),
# business isn't junk, and the market isn't risk-off.
ENTRY_MIN_PASSES = 4
ENTRY_MIN_BUFFETT = 10


# ---- Legends (Nov 11, 2026: v2, expanded to 8; drop the ones that don't predict returns) ----
# v3 (Nov 20, 2026, Langley): O'Neil + Momentum merged into one 'Growth' legend (business growth,
# no buying-near-highs); Cowen also credits a 'DCA zone' (quality stock deep below its band);
# Buffett can't pass commodity producers. O'Neil and Momentum are still computed as info columns.
LEGENDS = ["cowan", "buffett", "lynch", "growth", "greenblatt", "piotroski", "graham"]
LEGEND_LABELS = {"cowan": "Cowan", "buffett": "Buffett", "lynch": "Lynch", "growth": "Growth",
                 "greenblatt": "Greenblatt", "piotroski": "Piotroski", "graham": "Graham",
                 "oneil": "O'Neil", "momentum": "Momentum"}
# SCORING FREEZE (Dec 29, 2026, Langley approved): no rule changes until about April 2027, real bug fixes
# aside, so v4 gets a fair test. The January review is look-only.
SCORING_VERSION = "v4"
MIN_SALES_GROWTH = 0.10     # v4: non-DCA picks need sales growing 10%+ a year
DCA_ZONE_BELOW_BAND = -15   # % below the 20-week line
DCA_MIN_BUFFETT = 14        # only quality businesses (Buffett passes)
DCA_ZONE_POINTS = 14        # counts as Cowen agreeing (slow buying, not a lump sum)
# NYSE Fridays with no trading (Dec 27 audit fix): the week's last close is Thursday
# Second share class -> the one we keep (same company; don't log it twice)
SHARE_CLASS_DUPES = {"FOX": "FOXA", "GOOG": "GOOGL", "NWS": "NWSA", "BRK-A": "BRK-B",
                     "UA": "UAA", "LEN-B": "LEN", "BF-A": "BF-B", "HEI-A": "HEI",
                     "MOG-B": "MOG-A", "CWEN-A": "CWEN", "BIO-B": "BIO",
                     "CCL-A.TO": "CCL-B.TO", "CTC.TO": "CTC-A.TO", "RCI-A.TO": "RCI-B.TO", "TECK-A.TO": "TECK-B.TO"}

FRIDAY_HOLIDAYS = {"2026-04-03", "2026-12-25", "2027-01-01", "2027-03-26", "2027-06-18",
                   "2027-12-24", "2028-04-14"}
PIOTROSKI_TOP_N = 250   # how many top candidates get the full-statement Piotroski check


# Fed (FOMC) rate-decision days (2nd day of each meeting). Source: federalreserve.gov calendar;
# 2027 dates are the Fed's tentative schedule. Add 2028 when the Fed publishes it (usually ~Aug/Sep).
FOMC_DATES = [
    "2026-12-09",
    "2027-01-27", "2027-03-17", "2027-04-28", "2027-06-09",
    "2027-07-28", "2027-09-15", "2027-10-27", "2027-12-08",
]


# Close watch (Nov 18, 2026): daily detail on gold, silver, Bitcoin and MSTR.
# name: Yahoo ticker. Shown in brief.md and written to reports/watch.csv.
# Dec 24, 2026: dropped GLD/SLV (they duplicated CGL.C/PSLV; GLD/SLV still drive the commodity gate below)
CLOSE_WATCH = {
    "Bitcoin": "BTC-USD",
    "Gold (CGL.C/ZGLD)": "CGL-C.TO",
    "Silver (PSLV)": "PSLV.TO",
    "Wheaton (WPM)": "WPM.TO",
    "MSTR": "MSTR",
    "Tesla": "TSLA",
    "SpaceX": "SPCX",
}
BIG_MOVE = {"BTC-USD": 5, "MSTR": 8, "TSLA": 5, "SPCX": 5}   # % daily move that counts as "big"; others 3%


# Commodity gate (Nov 19, 2026): miners/producers can't be picks while the commodity itself is
# below its trend line. Yahoo industry -> proxy ticker. Missing data = no gate.
COMMODITY_PROXY = {"Gold": "GLD", "Silver": "SLV", "Copper": "CPER", "Oil": "USO",
                   "Uranium": "U-UN.TO"}
COMMODITY_GATE = {
    "Gold": "GLD",
    "Other Precious Metals & Mining": "SLV",
    "Silver": "SLV",
    "Copper": "CPER",
    "Oil & Gas E&P": "USO",
    "Oil & Gas Integrated": "USO",
    "Oil & Gas Drilling": "USO",
    "Oil & Gas Equipment & Services": "USO",
    "Uranium": "U-UN.TO",
}
