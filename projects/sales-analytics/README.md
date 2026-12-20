# E-commerce Performance | Olist real-world marketplace analytics

Educational portfolio analysis, AI-assisted, using the **Brazilian E-Commerce Public Dataset by Olist** (Kaggle).
- Original provider: [Olist on Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce).
- Downloaded identical-format gzip CSVs from the [public mirror](https://github.com/infobarbosa/dataset-olist); 99,441 order rows, 99,441 customer rows and 112,650 item rows.
- Data and derived aggregates: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Educational/non-commercial analysis; attribution retained. No raw identifiers or customer records are redistributed.
- Window: January 2017 through August 2018 (purchase date), excluding sparse boundary months. Currency: Brazilian real (BRL), not VND.

## Business questions
1. How do delivered merchandise value and order volume evolve?
2. Which customer states contribute most value?
3. How often do delivered orders arrive after the promised calendar date?

## Definitions and results
| Metric | Calculation | Result |
|---|---|---:|
| Orders in period | Distinct order IDs, all statuses | 99,092 |
| Delivered orders | Status = delivered | 96,211 |
| Delivered merchandise value (GMV proxy) | Sum item prices of delivered orders, excluding freight | R$13,181,027.13 |
| Average order value | Merchandise value / delivered orders with item rows | R$137.00 |
| Late delivery rate | Actual delivery calendar date after estimated date / valid delivered orders with both dates | 6.79% (6,531 / 96,203) |
| Cancellations | Status = canceled / all orders | 0.59% (580 / 99,092) |

Item prices are not platform revenue, net profit or payment receipts. The dataset cannot identify returns or refund rates reliably. The delivery KPI excludes missing or invalid actual delivery dates. Date-only comparison avoids classifying an on-time delivery later on the promised day as late. No future performance claim.

São Paulo (SP) contributed R$5.06m (~38.4% of delivered merchandise value). November 2017 had the highest monthly merchandise value in the selected period (~R$987.8k). Prioritize state-level fulfillment review where volume and late rate are both substantial; Rio de Janeiro had 1,495 late deliveries among 12,310 eligible deliveries (12.14%).

## Files and reproduction
- [monthly_state.csv](monthly_state.csv): anonymous aggregated month/state measures. Values ending in _cents are integer BRL cents.
- [monthly_state.json](monthly_state.json): same data in compact format; fields array describes the column order.
- [analyze_olist.py](analyze_olist.py): standard-library ETL, validations, monetary calculations and CRM segments.
- [analysis.sql](analysis.sql): example SQLite queries against the aggregate CSV.

Download the original CSVs from Kaggle, then run:
`python analyze_olist.py /path/to/csvs /path/to/output`.
Import monthly_state.csv into SQLite as monthly_state (numeric columns as numbers) or into Power BI/Excel; run the SQL queries. The script also emits the separate retention project aggregates. Do not commit raw customer data.
