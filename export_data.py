"""Export the five fixed Part B CSVs from blinkit_sla.db without manual edits."""
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
con = sqlite3.connect(ROOT / "blinkit_sla.db")
con.row_factory = sqlite3.Row

QUERIES = {
    "cluster_band_cells.csv": """
        WITH cell_summary AS (
            SELECT s.city, s.cluster, h.band, s.cluster || ' - ' || h.band AS cell_label,
                   COUNT(o.delivery_minutes) AS delivered_orders,
                   SUM(o.within_sla) AS within_sla_orders,
                   ROUND(SUM(o.within_sla)*100.0/COUNT(o.delivery_minutes),2) AS compliance_pct,
                   ROUND(AVG(o.delivery_minutes),2) AS avg_minutes
            FROM orders o JOIN dark_stores s ON o.store_id=s.store_id
            JOIN hour_bands h ON STRFTIME('%H',o.order_ts)=h.hour_text
            WHERE o.status='Delivered'
            GROUP BY s.city,s.cluster,h.band
            HAVING COUNT(o.delivery_minutes)>=150
        ), ranked AS (
            SELECT *, RANK() OVER (PARTITION BY city ORDER BY compliance_pct) AS rank_in_city,
                   RANK() OVER (ORDER BY compliance_pct) AS rank_overall
            FROM cell_summary
        )
        SELECT city,cluster,band,cell_label,delivered_orders,within_sla_orders,
               compliance_pct,avg_minutes,rank_overall FROM ranked ORDER BY rank_overall
    """,
    "daily_compliance.csv": """
        SELECT order_date,COUNT(delivery_minutes) AS delivered_orders,
               ROUND(SUM(within_sla)*100.0/COUNT(delivery_minutes),2) AS compliance_pct
        FROM orders WHERE status='Delivered' GROUP BY order_date ORDER BY order_date
    """,
    "category_compliance.csv": """
        SELECT category,COUNT(delivery_minutes) AS delivered_orders,
               ROUND(SUM(within_sla)*100.0/COUNT(delivery_minutes),2) AS compliance_pct
        FROM orders WHERE status='Delivered' GROUP BY category ORDER BY compliance_pct
    """,
}
for filename, sql in QUERIES.items():
    rows=con.execute(sql).fetchall()
    with (ROOT/filename).open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(rows[0].keys()); w.writerows([tuple(r) for r in rows])

first=con.execute("""SELECT ROUND(SUM(within_sla)*100.0/COUNT(delivery_minutes),2) FROM orders
 WHERE status='Delivered' AND order_date BETWEEN '2026-10-05' AND '2026-10-11'""").fetchone()[0]
last=con.execute("""SELECT ROUND(SUM(within_sla)*100.0/COUNT(delivery_minutes),2) FROM orders
 WHERE status='Delivered' AND order_date BETWEEN '2026-10-26' AND '2026-11-01'""").fetchone()[0]
overall=con.execute("SELECT ROUND(SUM(within_sla)*100.0/COUNT(delivery_minutes),2) FROM orders WHERE status='Delivered'").fetchone()[0]
with (ROOT/"kpi_summary.csv").open("w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["overall_compliance_pct","first_7_days_pct","last_7_days_pct"]); w.writerow([overall,first,last])

focus_sql="""
WITH cells AS (
 SELECT s.city,s.cluster,h.band,
        RANK() OVER (PARTITION BY s.city ORDER BY ROUND(SUM(o.within_sla)*100.0/COUNT(o.delivery_minutes),2)) AS rank_in_city,
        RANK() OVER (ORDER BY ROUND(SUM(o.within_sla)*100.0/COUNT(o.delivery_minutes),2)) AS rank_overall
 FROM orders o JOIN dark_stores s ON o.store_id=s.store_id
 JOIN hour_bands h ON STRFTIME('%H',o.order_ts)=h.hour_text
 WHERE o.status='Delivered' GROUP BY s.city,s.cluster,h.band
 HAVING COUNT(o.delivery_minutes)>=150
), selected AS (
 SELECT city,cluster,band FROM cells WHERE rank_in_city=1
 UNION
 SELECT city,cluster,band FROM cells WHERE rank_overall=(SELECT MAX(rank_overall) FROM cells)
)
SELECT o.order_id,s.city,s.cluster,h.band,o.delivery_minutes
FROM orders o JOIN dark_stores s ON o.store_id=s.store_id
JOIN hour_bands h ON STRFTIME('%H',o.order_ts)=h.hour_text
JOIN selected x ON x.city=s.city AND x.cluster=s.cluster AND x.band=h.band
WHERE o.status='Delivered' ORDER BY s.cluster,h.band,o.order_id
"""
rows=con.execute(focus_sql).fetchall()
with (ROOT/"focus_delivery_minutes.csv").open("w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(rows[0].keys()); w.writerows([tuple(r) for r in rows])
con.close()
print("Exported five CSVs from blinkit_sla.db")
