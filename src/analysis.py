import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Connect to SQLite database
conn = sqlite3.connect("data/ecommerce.db")

# Total revenue per customer query
query_revenue_customer = """
SELECT
    c.customer_id,
    c.country,
    ROUND(SUM(oi.quantity * oi.unit_price), 2) AS total_revenue
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY c.customer_id, c.country
ORDER BY total_revenue DESC;
"""

df_revenue_customer = pd.read_sql_query(query_revenue_customer, conn)

print("\nTotal revenue per customer")
print(df_revenue_customer)

#---------------------------------------------------

# Revenue per country query
query_revenue_country = """
SELECT
    c.country,
    ROUND(SUM(oi.quantity * oi.unit_price), 2) AS total_revenue
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY c.country
ORDER BY total_revenue DESC;
"""

df_revenue_country = pd.read_sql_query(query_revenue_country, conn)

print("\nRevenue per country")
print(df_revenue_country)

# Plot: Revenue per country
plt.figure()
plt.bar(df_revenue_country["country"], df_revenue_country["total_revenue"])
plt.xlabel("Country")
plt.ylabel("Total Revenue")
plt.title("Total Revenue per Country")
plt.tight_layout()

# Save Figure
plt.savefig("output/revenue_per_country.png")
plt.close()

#--------------------------------------------------

# AOV per country query
query_aov_country = """
SELECT
    country,
    ROUND(AVG(order_total), 2) AS avg_order_value
FROM (
    SELECT
        o.order_id,
        c.country,
        SUM(oi.quantity * oi.unit_price) AS order_total
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    JOIN order_items oi ON o.order_id = oi.order_id
    GROUP BY o.order_id, c.country
)
GROUP BY country
ORDER BY avg_order_value DESC;
"""

df_aov_country = pd.read_sql_query(query_aov_country, conn)

print("\nAverage Order Value per country")
print(df_aov_country)

# Plot: AOV per country
plt.figure()
plt.bar(df_aov_country["country"], df_aov_country["avg_order_value"])
plt.xlabel("Country")
plt.ylabel("Average Order Value")
plt.title("Average Order Value per Country")
plt.tight_layout()

# Save Figure
plt.savefig("output/aov_per_country.png")
plt.close()

conn.close()
