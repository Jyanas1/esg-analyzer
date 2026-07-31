"""
generate_data.py
Creates a synthetic ESG (Environmental, Social, Governance) dataset
for a fictional set of companies across several sectors.

Run:
    python scripts/generate_data.py
Output:
    data/esg_data.csv
"""

import csv
import random

random.seed(42)

SECTORS = ["Energy", "Technology", "Financials", "Healthcare", "Consumer Goods", "Industrials"]

COMPANY_NAMES = [
    "Aurora Energy", "Nimbus Tech", "Vertex Financial", "Halcyon Health",
    "Meridian Goods", "Ironclad Industrial", "Solace Power", "Quanta Systems",
    "Beacon Capital", "Wellspring Bio", "Cascade Retail", "Titan Manufacturing",
    "Lumen Grid", "Pixel Dynamics", "Trustline Bank", "Verdant Foods",
    "Orbital Materials", "Northstar Logistics", "Clearwater Utilities", "Apex Robotics",
]

def random_score(base, spread=15):
    return max(0, min(100, round(random.gauss(base, spread), 1)))

def generate_row(name, idx):
    sector = SECTORS[idx % len(SECTORS)]

    # Give each sector a slightly different ESG baseline to create realistic patterns
    sector_bias = {
        "Energy": (45, 55, 60),
        "Technology": (65, 60, 70),
        "Financials": (55, 60, 75),
        "Healthcare": (60, 70, 68),
        "Consumer Goods": (58, 62, 60),
        "Industrials": (50, 55, 58),
    }
    e_base, s_base, g_base = sector_bias[sector]

    e_score = random_score(e_base)
    s_score = random_score(s_base)
    g_score = random_score(g_base)
    esg_total = round((e_score + s_score + g_score) / 3, 1)

    # Loosely correlate annual return with ESG total + noise, so the analysis has signal
    annual_return = round(esg_total * 0.15 + random.gauss(0, 6), 2)
    market_cap_bn = round(random.uniform(2, 400), 1)

    return {
        "company": name,
        "sector": sector,
        "environmental_score": e_score,
        "social_score": s_score,
        "governance_score": g_score,
        "esg_total": esg_total,
        "annual_return_pct": annual_return,
        "market_cap_bn_usd": market_cap_bn,
    }

def main():
    rows = [generate_row(name, i) for i, name in enumerate(COMPANY_NAMES)]

    out_path = "data/esg_data.csv"
    with open(out_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows to {out_path}")

if __name__ == "__main__":
    main()
