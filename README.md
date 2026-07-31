# ESG Score & Financial Performance Analyzer

A Python/Matplotlib project that analyzes Environmental, Social, and Governance (ESG) scores across a portfolio of companies and visualizes how they relate to stock performance, sector trends, and each other.

Built as a portfolio piece to demonstrate data analysis, visualization, and clean Python project structure — swap in real ESG data (e.g. from MSCI, Sustainalytics, or Refinitiv exports) to turn this into a live analysis tool.

## What it does

- Loads company-level ESG and financial data from a CSV
- Generates four charts with Matplotlib:
  1. **Average ESG score by sector** — bar chart
  2. **ESG score vs. annual return** — scatter plot with linear trend line
  3. **E / S / G component breakdown** — stacked horizontal bar per company
  4. **Correlation heatmap** — relationships between ESG components, returns, and market cap

## Project structure

```
esg-analyzer/
├── data/
│   └── esg_data.csv          # dataset (synthetic by default)
├── scripts/
│   ├── generate_data.py      # creates the synthetic dataset
│   └── analyze.py            # loads data and generates all charts
├── output/                   # generated PNG charts land here
├── requirements.txt
└── README.md
```

## Getting started

```bash
git clone https://github.com/<your-username>/esg-analyzer.git
cd esg-analyzer
pip install -r requirements.txt

# (optional) regenerate the synthetic dataset
python scripts/generate_data.py

# run the analysis and produce charts
python scripts/analyze.py
```

Charts are saved to `output/`.

## Using real data

Replace `data/esg_data.csv` with your own dataset, keeping these columns:

| column | description |
|---|---|
| `company` | Company name |
| `sector` | Industry sector |
| `environmental_score` | 0–100 |
| `social_score` | 0–100 |
| `governance_score` | 0–100 |
| `esg_total` | Average of the three, or a provider's composite score |
| `annual_return_pct` | Stock's annual return, % |
| `market_cap_bn_usd` | Market capitalization, $bn |

## Sample insight

In the synthetic dataset, Technology and Healthcare sectors show the highest average ESG scores, and ESG total shows a mild positive correlation with annual return — illustrating the kind of pattern this template is built to surface once real data is plugged in.

## Possible extensions

- Pull live ESG data via an API (e.g. Yahoo Finance `sustainability` field, or a provider API)
- Add a time-series view of ESG score trends per company
- Build an interactive dashboard (Streamlit/Plotly Dash) on top of the same data layer
- Add unit tests for the data-loading and metric functions

## License

MIT — free to use and adapt.
