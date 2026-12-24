# Methodology

## Source and scope
The project uses the supplied `online_retail_II.xlsx` workbook. The two sheets, `Year 2009-2010` and `Year 2010-2011`, are loaded and concatenated without replacing the source data. The workbook is kept under `data/raw/` locally and excluded from GitHub because it is large; users should download or copy the supplied workbook to that path before running the notebooks.

## Cleaning decisions
- Text fields are stripped and whitespace is normalised.
- Invoice dates are parsed as datetimes.
- Cancellation invoices are identified by invoice numbers beginning with `C`; they remain in the flagged table but are excluded from standard positive-sales KPIs.
- Negative quantities are treated as returns; they remain available for return analysis.
- Zero or negative prices are flagged and excluded from positive-sales revenue KPIs.
- Duplicate records and missing values are reported. Rows are not blindly deleted from the preserved raw/flagged table.
- Standard sales analysis uses valid, positive-quantity, positive-price, non-cancelled transactions.
- Revenue is calculated as `quantity × unit_price`.
- Revenue charts cap the visual axis at the 99th percentile where necessary to keep the central distribution readable; calculations use the full valid-sales data.

## RFM segmentation
Customer-level Recency, Frequency, and Monetary values are calculated from known-customer positive sales. Recency is days since the most recent purchase relative to one day after the latest transaction date. Frequency is the number of distinct invoices, and Monetary is total revenue. Quartile scores are combined into descriptive segments: Champions, At risk, Loyal / high value, and Developing. These labels are analytical groupings, not ground truth.

## Reproducibility
The first notebook run creates a local pickle cache under `data/processed/`. This speeds up later notebooks while leaving the workbook as the source of truth.
