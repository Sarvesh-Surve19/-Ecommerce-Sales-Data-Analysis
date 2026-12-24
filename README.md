# E-Commerce Sales Data Analysis and Customer Insights

Industry-style analysis of the supplied **Online Retail II** transaction workbook. The project combines both workbook sheets, applies business-aware transaction flags, measures sales and product performance, and segments known customers with RFM analysis.

> **Data note:** This repository does not commit the large raw workbook. Place the supplied `online_retail_II.xlsx` at `data/raw/online_retail_II.xlsx` before running the notebooks. The raw workbook is preserved locally and the code never fabricates replacement data.

## Business problem

An online retailer needs to understand revenue patterns, country and product performance, transaction quality, and customer value. The analysis answers these questions with transparent, reproducible calculations from the supplied data.

## Objectives

- Combine and understand both Online Retail II workbook sheets.
- Audit missing values, duplicates, cancellations, returns, invalid prices, and data types.
- Calculate sales, product, country, and customer KPIs.
- Identify monthly trends and high-performing products/countries.
- Build an explainable RFM customer segmentation.
- Communicate business insights without treating correlation as causation.

## Technology stack

Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn-compatible workflow, Jupyter Notebook, and OpenPyXL.

## Actual dataset results

All values below are calculated from the supplied workbook:

- Raw combined rows: **1,067,371** across **['invoice', 'stock_code', 'description', 'quantity', 'invoice_date', 'unit_price', 'customer_id', 'country', 'source_sheet']**.
- Valid positive-sales rows used for standard KPIs: **1,029,609**.
- Date range: **2009-12-01 07:45:00 to 2011-12-09 12:50:00**.
- Total positive-sales revenue: **20,913,891.47**.
- Positive-sales invoices: **40,077**.
- Known customers: **5,878**; unique products: **4,916**.
- Cancelled rows: **19,494**; return rows: **22,950**; non-positive-price rows: **6,207**.
- Average positive-sales order value: **521.84**.

### Top countries by revenue

| Country | Revenue |
|---|---:|
| United Kingdom | 17,814,055.93 |\n| EIRE | 664,050.09 |\n| Netherlands | 554,230.69 |\n| Germany | 430,703.79 |\n| France | 356,746.51 |\n| Australia | 169,900.61 |\n| Spain | 109,127.21 |\n| Switzerland | 100,988.99 |\n| Sweden | 91,869.82 |\n| Denmark | 69,862.19 |\n

### RFM segment counts

- **Developing:** 2,462 customers\n- **Champions:** 1,806 customers\n- **At risk:** 888 customers\n- **Loyal / high value:** 722 customers\n

## Visualisations

![Monthly sales trend](outputs/charts/monthly_sales_trend.png)

![Top countries](outputs/charts/top_10_countries_revenue.png)

![Top products](outputs/charts/top_10_products_revenue.png)

![Sales distribution](outputs/charts/sales_distribution.png)

![Quantity versus revenue](outputs/charts/quantity_vs_revenue.png)

![Revenue box plot](outputs/charts/revenue_boxplot.png)

![Correlation heatmap](outputs/charts/correlation_heatmap.png)

![Customer segmentation](outputs/charts/customer_segments.png)

## Repository structure

```text
ecommerce-sales-data-analysis/
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── data/raw/online_retail_II.xlsx  # local input, excluded from GitHub
├── data/processed/                  # local cache, excluded from GitHub
├── notebooks/                       # seven guided notebooks
├── src/                             # reusable loading, cleaning, EDA, visualisation, and RFM code
├── outputs/charts/
├── outputs/reports/
└── docs/methodology.md
```

## Installation and execution

```bash
git clone https://github.com/Sarvesh-Surve19/ecommerce-sales-data-analysis.git
cd ecommerce-sales-data-analysis
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
# Copy online_retail_II.xlsx into data/raw/
python -m ipykernel install --user --name ecommerce-retail
jupyter notebook
```

Run notebooks `01` through `07` in order. The first notebook loads and caches the workbook; later notebooks reuse the local cache.

## Cleaning and business interpretation

Cancellations, returns, and invalid prices are flagged rather than silently erased. Standard positive-sales KPIs exclude cancelled invoices, negative quantities, and non-positive prices because these records do not represent ordinary completed sales. Returns remain useful for a separate operational analysis. Revenue charts may cap their displayed axis at the 99th percentile for readability, while the calculations retain all valid transactions.

## Limitations and future improvements

The dataset reflects a historical retail business and may contain missing customer IDs, unusual bulk transactions, returns, and product-description inconsistencies. Revenue is not profit, and customer segments are descriptive rather than predictive. Future work could add cohort retention, country-level return rates, profit/margin data, forecasting, validated customer-lifetime-value modelling, and a dashboard.
