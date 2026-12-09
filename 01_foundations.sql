-- (a) WHERE: stores in Mumbai
SELECT * FROM dark_stores WHERE city = 'Mumbai';

-- (b) DISTINCT: list of clusters
SELECT DISTINCT cluster FROM dark_stores ORDER BY cluster;

-- (c) LIKE with %: stores whose name starts with Powai
SELECT * FROM dark_stores WHERE store_name LIKE 'Powai%';

-- (d) ORDER BY + LIMIT: five slowest delivered orders; ties by order_id ascending
SELECT order_id, delivery_minutes FROM orders
WHERE delivery_minutes IS NOT NULL
ORDER BY delivery_minutes DESC, order_id ASC LIMIT 5;

-- (e) BETWEEN: delivered orders taking 11 through 15 minutes inclusive
SELECT * FROM orders WHERE status='Delivered' AND delivery_minutes BETWEEN 11 AND 15;

-- (f) IS NULL: orders with no delivery time
SELECT * FROM orders WHERE delivery_minutes IS NULL;

-- (g) Temporary aliased column
SELECT order_id, delivery_minutes, delivery_minutes - 10 AS minutes_over_sla
FROM orders WHERE status='Delivered';
