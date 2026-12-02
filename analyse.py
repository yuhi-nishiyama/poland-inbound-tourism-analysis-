"""Validate official rounded tourism estimates and print a compact summary."""
import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parent
def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))
m = read("monthly.csv")
c = read("markets.csv")
annual = {2024:19723, 2025:21414}
assert len(m) == 12 and len({r["market"] for r in c}) == len(c)
for year, total in annual.items():
    key = f"{year}_thousand"
    # Published estimates rounded independently; annual total is authoritative.
    assert abs(sum(float(r[key]) for r in m)-total) < 15
    assert abs(sum(float(r[key]) for r in c)-total) < 15
print(f"2025: {annual[2025]/1000:.2f}m (+{(annual[2025]/annual[2024]-1)*100:.1f}%)")
key = "2025_thousand"
for r in sorted(c,key=lambda r:float(r[key]),reverse=True)[:5]:
    print(f"{r['market']}: {float(r[key])/1000:.2f}m")
print("Peak month:",max(m,key=lambda r:float(r[key]))["month"])

# Business-focused indicators; all counts in thousands unless specified.
print("\nLargest increases in trips (thousands)")
named = [r for r in c if not r["market"].startswith("Other")]
for r in sorted(named, key=lambda r: float(r[key])-float(r["2024_thousand"]), reverse=True)[:5]:
    print(f"{r['market']}: +{float(r[key])-float(r['2024_thousand']):,.1f}k")
months = {int(r["month"]): float(r[key]) for r in m}
print(f"Jul-Aug share: {(months[7]+months[8])/annual[2025]:.1%}")
print(f"Aug / Feb: {months[8]/months[2]:.2f}x")
print("\n2026 accommodation arrivals (different statistical population)")
for r in read("latest_2026.csv"):
    print(f"{r['period']}: {float(r['foreign_arrivals_m']):.1f}m, YoY +{r['foreign_yoy_pct']}%")
spending = {r["market"]: float(r["usd_per_trip"]) for r in read("spending.csv")}
print(f"2025 estimated spending excluding resale: USD {annual[2025]*spending['All markets']/1_000_000:.2f}bn")
print(f"Overseas group / all markets: {spending['Overseas group']/spending['All markets']:.2f}x")
print("\n2027 scenarios (not validated forecasts)")
for growth in (0, .05, .10):
    print(f"Growth {growth:+.0%}: {22.8*(1+growth):.2f}m")

# Concentration and staffing indicators used in the December business brief.
print(f"June–September share: {sum(months[i] for i in range(6,10))/annual[2025]:.1%}")
core = sum(float(r[key]) for r in c if r["market"] in {"Germany", "Ukraine"})
print(f"Germany and Ukraine share: {core/annual[2025]:.1%}")
