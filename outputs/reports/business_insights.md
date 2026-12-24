# Business Insights and Recommendations

## Scope
This report uses the supplied Online Retail II workbook, combining both sheets. Standard sales KPIs use valid positive-quantity, positive-price, non-cancelled transactions; returns and cancellations remain separately flagged.

## Results

- Combined raw rows: **1,067,371**.
- Valid sales rows: **1,029,609**.
- Revenue: **20,913,891.47**.
- Positive-sales invoices: **40,077**.
- Average order value: **521.84**.
- Known customers: **5,878**.
- Unique products: **4,916**.
- Date range: **2009-12-01 07:45:00 to 2011-12-09 12:50:00**.

## Business insights

### Country performance
The country revenue table and chart show where sales are concentrated. Concentration can support prioritised account, fulfilment, and localisation decisions, but revenue alone does not reveal margin or delivery cost.

### Product performance
The top-product analysis identifies items that contribute the most revenue and quantities. These products are candidates for inventory monitoring and merchandising analysis; they should not automatically be treated as the most profitable because unit costs are unavailable.

### Customer value
RFM analysis creates **5,878** known-customer profiles. Segment counts are: Developing = 2,462, Champions = 1,806, At risk = 888, Loyal / high value = 722. Champions and Loyal / high value customers are appropriate groups for retention hypotheses, while At risk customers may be candidates for win-back testing.

### Time pattern
The monthly revenue trend is useful for identifying peaks, troughs, and possible seasonal planning needs. The trend is descriptive; causal explanations require additional information such as promotions, stock availability, and calendar events.

## Recommendations

1. Prioritise operational monitoring for the highest-revenue countries and products.
2. Design retention experiments for Champions and Loyal / high value customers.
3. Investigate At risk customers using recency-aware communications.
4. Track cancellations and returns as separate quality and service KPIs.
5. Add margin, shipping, promotion, and channel data before making profitability decisions.
6. Use A/B tests or quasi-experimental designs before claiming that an intervention improved revenue.

## Limitations

Customer IDs are missing for some transactions, revenue is not profit, and unusual transactions may represent wholesale orders or data-quality issues. RFM quartiles are relative to this dataset and should be recalculated for future periods.
