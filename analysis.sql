-- SQLite: import orders.json with load_sqlite.py. All records are synthetic.
SELECT channel, COUNT(*) AS orders, SUM(status='Completed') AS completed,
       SUM(net_vnd) AS net_sales_vnd,
       ROUND(100.0*SUM(status='Returned')/NULLIF(SUM(status IN ('Completed','Returned')),0),2) AS return_rate_pct,
       ROUND(1.0*SUM(net_vnd)/NULLIF(SUM(status='Completed'),0),0) AS aov_vnd,
       SUM(net_vnd-cogs_vnd-fee_vnd-fulfillment_vnd) AS contribution_vnd
FROM orders GROUP BY channel ORDER BY net_sales_vnd DESC;

SELECT substr(date,1,7) AS month, SUM(net_vnd) AS net_sales_vnd,
       SUM(net_vnd-cogs_vnd-fee_vnd-fulfillment_vnd) AS contribution_vnd
FROM orders GROUP BY month ORDER BY month;

SELECT category, product, SUM(net_vnd) AS net_sales_vnd,
       SUM(CASE WHEN status='Completed' THEN qty ELSE 0 END) AS units
FROM orders GROUP BY category,product ORDER BY net_sales_vnd DESC;
