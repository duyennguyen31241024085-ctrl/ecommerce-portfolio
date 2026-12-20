-- SQLite example; import monthly_state.csv as monthly_state with header.
-- Aggregate source: Olist on Kaggle, CC BY-NC-SA 4.0.
SELECT SUM(orders) AS orders, SUM(delivered) AS delivered,
       ROUND(SUM(gmv_cents)/100.0,2) AS merchandise_brl,
       ROUND(SUM(gmv_cents)/100.0/NULLIF(SUM(priced_orders),0),2) AS aov_brl,
       ROUND(100.0*SUM(late)/NULLIF(SUM(delivery_eligible),0),2) AS late_pct
FROM monthly_state;
SELECT month,SUM(orders) AS orders,ROUND(SUM(gmv_cents)/100.0,2) AS merchandise_brl
FROM monthly_state GROUP BY month ORDER BY month;
SELECT state,SUM(delivered) AS delivered, SUM(late) AS late,
       ROUND(100.0*SUM(late)/NULLIF(SUM(delivery_eligible),0),2) AS late_pct,
       ROUND(SUM(gmv_cents)/100.0,2) AS merchandise_brl
FROM monthly_state GROUP BY state ORDER BY merchandise_brl DESC;
