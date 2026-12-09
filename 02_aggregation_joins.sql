-- (a1) Overall compliance: <= 10; delivered denominator only
SELECT ROUND(SUM(within_sla)*100.0/COUNT(delivery_minutes),2) AS overall_compliance_pct
FROM orders;

-- (a2) Strict < 10 comparison using the same delivered denominator
SELECT ROUND(COUNT(*)*100.0/(SELECT COUNT(delivery_minutes) FROM orders),2) AS strict_under_10_pct
FROM orders WHERE delivery_minutes < 10;

-- (b1) Compliance by city
SELECT s.city, COUNT(o.delivery_minutes) AS delivered_orders,
ROUND(SUM(o.within_sla)*100.0/COUNT(o.delivery_minutes),2) AS compliance_pct
FROM orders o INNER JOIN dark_stores s ON o.store_id=s.store_id
WHERE o.status='Delivered' GROUP BY s.city ORDER BY compliance_pct DESC;

-- (b2) Compliance by cluster
SELECT s.cluster, COUNT(o.delivery_minutes) AS delivered_orders,
ROUND(SUM(o.within_sla)*100.0/COUNT(o.delivery_minutes),2) AS compliance_pct
FROM orders o INNER JOIN dark_stores s ON o.store_id=s.store_id
WHERE o.status='Delivered' GROUP BY s.cluster ORDER BY compliance_pct ASC;

-- (c) Compliance by hour band
SELECT h.band, COUNT(o.delivery_minutes) AS delivered_orders,
ROUND(SUM(o.within_sla)*100.0/COUNT(o.delivery_minutes),2) AS compliance_pct
FROM orders o INNER JOIN hour_bands h ON STRFTIME('%H',o.order_ts)=h.hour_text
WHERE o.status='Delivered' GROUP BY h.band ORDER BY compliance_pct ASC;

-- (d) Category compliance, >1000 delivered orders
SELECT o.category, COUNT(o.delivery_minutes) AS delivered_orders,
ROUND(SUM(o.within_sla)*100.0/COUNT(o.delivery_minutes),2) AS compliance_pct
FROM orders o WHERE o.status='Delivered' GROUP BY o.category
HAVING COUNT(o.delivery_minutes)>1000 ORDER BY compliance_pct ASC;

-- (e) LEFT JOIN includes stores with zero orders
SELECT s.store_name, COUNT(o.order_id) AS orders_handled
FROM dark_stores s LEFT JOIN orders o ON s.store_id=o.store_id
GROUP BY s.store_id,s.store_name ORDER BY orders_handled ASC,s.store_name;
