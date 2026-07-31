"""
analyze.py
Loads the ESG dataset and produces four matplotlib visualizations
that would be useful in a CV / portfolio project:

  1. Average ESG score by sector (bar chart)
  2. ESG total score vs annual stock return (scatter + trend line)
  3. E / S / G component breakdown per company (stacked bar)
  4. Correlation heatmap between ESG components, return, and market cap

Run:
    python scripts/analyze.py
Output:
    output/*.png
"""

import csv
import os
import numpy as np
import matplotlib.pyplot as plt

DATA_PATH = "data/esg_data.csv"
OUT_DIR = "output"

plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "axes.edgecolor": "#333333",
    "axes.titleweight": "bold",
    "font.size": 10,
})

def load_data(path):
    rows = []
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        for r in reader:
            rows.append({
                "company": r["company"],
                "sector": r["sector"],
                "e": float(r["environmental_score"]),
                "s": float(r["social_score"]),
                "g": float(r["governance_score"]),
                "esg_total": float(r["esg_total"]),
                "annual_return_pct": float(r["annual_return_pct"]),
                "market_cap_bn_usd": float(r["market_cap_bn_usd"]),
            })
    return rows

def chart_sector_bar(rows):
    sectors = sorted(set(r["sector"] for r in rows))
    avgs = [np.mean([r["esg_total"] for r in rows if r["sector"] == s]) for s in sectors]

    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(sectors, avgs, color="#2E7D5B")
    ax.bar_label(bars, fmt="%.1f", padding=3)
    ax.set_ylabel("Average ESG Score")
    ax.set_title("Average ESG Score by Sector")
    ax.set_ylim(0, 100)
    plt.xticks(rotation=25, ha="right")
    fig.tight_layout()
    fig.savefig(f"{OUT_DIR}/01_sector_esg_avg.png", dpi=150)
    plt.close(fig)

def chart_scatter_return(rows):
    x = np.array([r["esg_total"] for r in rows])
    y = np.array([r["annual_return_pct"] for r in rows])

    slope, intercept = np.polyfit(x, y, 1)
    trend_x = np.linspace(x.min(), x.max(), 100)
    trend_y = slope * trend_x + intercept

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(x, y, color="#1F6FB2", s=60, alpha=0.8, edgecolor="white")
    ax.plot(trend_x, trend_y, color="#D9534F", linewidth=2, label=f"Trend (slope={slope:.2f})")
    ax.set_xlabel("ESG Total Score")
    ax.set_ylabel("Annual Return (%)")
    ax.set_title("ESG Score vs Annual Stock Return")
    ax.legend()
    fig.tight_layout()
    fig.savefig(f"{OUT_DIR}/02_esg_vs_return.png", dpi=150)
    plt.close(fig)

def chart_stacked_components(rows):
    rows_sorted = sorted(rows, key=lambda r: r["esg_total"], reverse=True)
    companies = [r["company"] for r in rows_sorted]
    e = [r["e"] for r in rows_sorted]
    s = [r["s"] for r in rows_sorted]
    g = [r["g"] for r in rows_sorted]

    fig, ax = plt.subplots(figsize=(9, 8))
    y_pos = np.arange(len(companies))
    ax.barh(y_pos, e, color="#2E7D5B", label="Environmental")
    ax.barh(y_pos, s, left=e, color="#1F6FB2", label="Social")
    ax.barh(y_pos, g, left=np.array(e) + np.array(s), color="#D9A62E", label="Governance")
    ax.set_yticks(y_pos)
    ax.set_yticklabels(companies, fontsize=8)
    ax.invert_yaxis()
    ax.set_xlabel("Score (stacked)")
    ax.set_title("E / S / G Component Breakdown by Company")
    ax.legend(loc="lower right")
    fig.tight_layout()
    fig.savefig(f"{OUT_DIR}/03_esg_components_stacked.png", dpi=150)
    plt.close(fig)

def chart_correlation_heatmap(rows):
    labels = ["environmental", "social", "governance", "esg_total", "annual_return", "market_cap"]
    matrix = np.array([
        [r["e"], r["s"], r["g"], r["esg_total"], r["annual_return_pct"], r["market_cap_bn_usd"]]
        for r in rows
    ])
    corr = np.corrcoef(matrix, rowvar=False)

    fig, ax = plt.subplots(figsize=(7, 6))
    im = ax.imshow(corr, cmap="RdYlGn", vmin=-1, vmax=1)
    ax.set_xticks(range(len(labels)))
    ax.set_yticks(range(len(labels)))
    ax.set_xticklabels(labels, rotation=45, ha="right")
    ax.set_yticklabels(labels)
    for i in range(len(labels)):
        for j in range(len(labels)):
            ax.text(j, i, f"{corr[i, j]:.2f}", ha="center", va="center", fontsize=8)
    ax.set_title("Correlation Heatmap: ESG Metrics & Financials")
    fig.colorbar(im, ax=ax, shrink=0.8, label="Correlation")
    fig.tight_layout()
    fig.savefig(f"{OUT_DIR}/04_correlation_heatmap.png", dpi=150)
    plt.close(fig)

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    rows = load_data(DATA_PATH)

    chart_sector_bar(rows)
    chart_scatter_return(rows)
    chart_stacked_components(rows)
    chart_correlation_heatmap(rows)

    print(f"Generated 4 charts in '{OUT_DIR}/'")

if __name__ == "__main__":
    main()
