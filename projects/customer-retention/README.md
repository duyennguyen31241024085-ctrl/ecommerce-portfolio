# Customer Retention & CRM Segmentation | Individual portfolio project

Educational, AI-assisted analysis of the real [Olist dataset on Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), using anonymized owner-published records via the [public mirror](https://github.com/infobarbosa/dataset-olist). Aggregate data is licensed [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

## Business problem
How can a marketplace prioritize retention resources based on observed repeat purchases, instead of sending every customer the same promotion?

## Method
Join orders and customers by customer_id, count distinct delivered orders by customer_unique_id, and include orders with item records. Observe purchases from 2017-01-01 through 2018-08-31; reference date 2018-09-01. Frequency is delivered orders within the window; recency is days since last purchase as of reference date; monetary value is sum of item prices excluding freight. Segment by frequency (1 vs ≥2) and recency (≤90 vs >90 days). This is rule-based segmentation, not a predictive model.

## Findings and proposed actions
| Segment | Customers | Action to test |
|---|---:|---|
| Recent single purchase | 17,470 | Post-purchase onboarding and relevant next-order recommendations |
| Older single purchase | 72,845 | Controlled win-back test; suppress nonconsenting or inactive contacts |
| Recent repeat | 603 | Loyalty/early access and cross-sell |
| Older repeat | 2,186 | Re-engagement based on previous categories |

2,789 of 93,104 observed delivered-order customers bought at least twice within the window (3.00%). This is an observed repeat-purchase share, not a lifetime retention or churn rate; recent buyers had less opportunity to repurchase and off-platform purchases are unavailable.

## Proposed experiment (not implemented)
Randomly assign eligible consenting recent single-purchase customers to a recommendation message vs holdout. Primary outcome: repeat delivered-order rate in 30 days; secondary: incremental merchandise value per eligible customer and discount cost; guardrails: cancellations, unsubscribes, complaints. Evaluate incremental lift, not an unsupported claim of conversion. No outreach or customer targeting has been performed.

## Deliverables
- [segments.csv](segments.csv): aggregate counts, orders, value in BRL cents, summed recency days.
- [segments.json](segments.json): dashboard data with window and threshold.
- [ETL script](../sales-analytics/analyze_olist.py): reproduce from source data and verify exact customer counts.

Only aggregate groups are published. No individual records, emails or customer identifiers.
