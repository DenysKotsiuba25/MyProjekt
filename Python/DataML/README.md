# Python Data/ML — Sales Analysis Project

End-to-end data analysis project: EDA, visualizations, and linear regression on 2023 sales data.

## Project Structure

```
DataML/
├── data/
│   └── sales_data.csv          # Sample sales dataset (120 rows)
├── notebooks/
│   └── sales_analysis.ipynb    # Full EDA + ML notebook
├── src/
│   └── analyze.py              # CLI analysis script
├── plots/                      # Auto-generated charts
├── .devcontainer/
│   └── devcontainer.json       # Cloud Code / Dev Container config
├── requirements.txt
└── README.md
```

## Quick Start

### Option A — Dev Container (one click in VS Code / Cloud Code)
1. Open the project folder in VS Code
2. When prompted, click **"Reopen in Container"**
3. Wait for the container to build (~2 min first time)
4. Open `notebooks/sales_analysis.ipynb` and run all cells

### Option B — Local

```bash
# 1. Create virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run CLI analysis script
python src/analyze.py

# 4. Launch Jupyter
jupyter notebook notebooks/sales_analysis.ipynb
```

### CLI Options

```bash
python src/analyze.py --data data/sales_data.csv --plots plots/
```

## Dataset

`data/sales_data.csv` — 120 sales transactions with:

| Column | Description |
|---|---|
| `date` | Transaction date (2023) |
| `region` | North / South / East / West |
| `product` | Laptop / Phone / Tablet / Headphones |
| `sales` | Revenue in USD |
| `units` | Units sold |
| `price` | Unit price |
| `discount` | Discount rate (0–0.1) |
| `customer_age` | Buyer age |
| `customer_gender` | Male / Female |
| `rating` | Customer rating (1–5) |

## Notebook Contents

1. **Load & Inspect** — shape, dtypes, missing value detection
2. **Data Cleaning** — fill missing sales, feature engineering (month, quarter)
3. **Chart 1** — Monthly revenue trend with linear trendline
4. **Chart 2** — Product histogram, bar chart, pie chart
5. **Chart 3** — Age vs Sales scatter + Region/Quarter heatmap
6. **Interactive** — Plotly line chart (monthly by product)
7. **Linear Regression** — Scikit-learn model, R² / RMSE, feature coefficients
8. **Summary** — Key KPIs

## Example Results

```
Total Revenue : $143,640.00
Best Product  : Laptop
Best Region   : West
Best Month    : December
Avg Rating    : 4.35 / 5.0
Model R²      : 0.9821
```

## Dependencies

| Library | Version | Purpose |
|---|---|---|
| pandas | 2.2.2 | Data manipulation |
| numpy | 1.26.4 | Numerical operations |
| matplotlib | 3.9.0 | Static charts |
| seaborn | 0.13.2 | Statistical visualizations |
| scikit-learn | 1.5.0 | Linear regression |
| plotly | 5.22.0 | Interactive charts |
| jupyter | 1.0.0 | Notebook environment |
