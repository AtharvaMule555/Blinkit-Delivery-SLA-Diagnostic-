WITH cell_summary AS (
 SELECT s.city,s.cluster,h.band,s.cluster || ' - ' || h.band AS cell_label,
 COUNT(o.delivery_minutes) AS delivered_orders,SUM(o.within_sla) AS within_sla_orders,
 ROUND(SUM(o.within_sla)*100.0/COUNT(o.delivery_minutes),2) AS compliance_pct,
 ROUND(AVG(o.delivery_minutes),2) AS avg_minutes
 FROM orders o
 INNER JOIN dark_stores s ON o.store_id=s.store_id
 INNER JOIN hour_bands h ON STRFTIME('%H',o.order_ts)=h.hour_text
 WHERE o.status='Delivered'
 GROUP BY s.city,s.cluster,h.band
 HAVING COUNT(o.delivery_minutes)>=150
)
SELECT *,RANK() OVER(PARTITION BY city ORDER BY compliance_pct ASC) AS rank_in_city,
 RANK() OVER(ORDER BY compliance_pct ASC) AS rank_overall
FROM cell_summary ORDER BY rank_overall,city,cluster,band;
