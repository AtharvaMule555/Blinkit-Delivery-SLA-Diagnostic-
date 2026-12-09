-- Table row counts
SELECT COUNT(*) AS dark_stores_rows FROM dark_stores; -- 13
SELECT COUNT(*) AS hour_bands_rows FROM hour_bands; -- 17
SELECT COUNT(*) AS orders_rows FROM orders; -- 6000

-- Order status counts
SELECT status, COUNT(*) AS orders_count
FROM orders GROUP BY status ORDER BY status;
-- Cancelled: 384; Delivered: 5616
