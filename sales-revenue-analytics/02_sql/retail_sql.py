import pandas as pd
import sqlite3
import os

# ── Load clean CSV ─────────────────────────────────────────────
path = r"C:\Users\dell\Downloads\retail_clean.csv"
df = pd.read_csv(path, parse_dates=['invoicedate'])

# ── Load into SQLite ───────────────────────────────────────────
conn = sqlite3.connect(":memory:")
df.to_sql("retail", conn, index=False, if_exists="replace")
print("Data loaded into SQLite. Rows:", len(df))

# ── Helper to run queries ──────────────────────────────────────
def run_query(title, sql):
    result = pd.read_sql_query(sql, conn)
    print(f"\n{'='*55}")
    print(f"Q: {title}")
    print('='*55)
    print(result.to_string(index=False))
    return result

# ── Q1: Total revenue by year ──────────────────────────────────
q1 = run_query("Total Revenue by Year", """
    SELECT year,
           ROUND(SUM(revenue), 2) AS total_revenue,
           COUNT(DISTINCT invoice) AS total_orders,
           COUNT(DISTINCT customer_id) AS unique_customers
    FROM retail
    GROUP BY year
    ORDER BY year
""")

# ── Q2: Monthly revenue trend ─────────────────────────────────
q2 = run_query("Monthly Revenue Trend", """
    SELECT year, month, month_name,
           ROUND(SUM(revenue), 2) AS monthly_revenue,
           COUNT(DISTINCT invoice) AS orders
    FROM retail
    GROUP BY year, month, month_name
    ORDER BY year, month
""")

# ── Q3: Top 10 countries by revenue ───────────────────────────
q3 = run_query("Top 10 Countries by Revenue", """
    SELECT country,
           ROUND(SUM(revenue), 2) AS total_revenue,
           COUNT(DISTINCT customer_id) AS unique_customers,
           COUNT(DISTINCT invoice) AS total_orders
    FROM retail
    GROUP BY country
    ORDER BY total_revenue DESC
    LIMIT 10
""")

# ── Q4: Top 10 products by revenue ────────────────────────────
q4 = run_query("Top 10 Products by Revenue", """
    SELECT stockcode, description,
           ROUND(SUM(revenue), 2) AS total_revenue,
           ROUND(SUM(quantity), 0) AS units_sold
    FROM retail
    GROUP BY stockcode, description
    ORDER BY total_revenue DESC
    LIMIT 10
""")

# ── Q5: Top 10 products by quantity ───────────────────────────
q5 = run_query("Top 10 Products by Quantity Sold", """
    SELECT stockcode, description,
           ROUND(SUM(quantity), 0) AS units_sold,
           ROUND(SUM(revenue), 2) AS total_revenue
    FROM retail
    GROUP BY stockcode, description
    ORDER BY units_sold DESC
    LIMIT 10
""")

# ── Q6: Top 10 customers by revenue ───────────────────────────
q6 = run_query("Top 10 Customers by Revenue", """
    SELECT customer_id,
           ROUND(SUM(revenue), 2) AS total_spent,
           COUNT(DISTINCT invoice) AS total_orders,
           ROUND(SUM(revenue) / COUNT(DISTINCT invoice), 2) AS avg_order_value
    FROM retail
    GROUP BY customer_id
    ORDER BY total_spent DESC
    LIMIT 10
""")

# ── Q7: Revenue by quarter ─────────────────────────────────────
q7 = run_query("Revenue by Quarter", """
    SELECT year, quarter,
           ROUND(SUM(revenue), 2) AS quarterly_revenue,
           COUNT(DISTINCT invoice) AS orders
    FROM retail
    GROUP BY year, quarter
    ORDER BY year, quarter
""")

# ── Q8: Unique customers per country ──────────────────────────
q8 = run_query("Unique Customers per Country", """
    SELECT country,
           COUNT(DISTINCT customer_id) AS unique_customers,
           COUNT(DISTINCT invoice) AS total_orders
    FROM retail
    GROUP BY country
    ORDER BY unique_customers DESC
    LIMIT 15
""")

# ── Q9: Average order value per country ───────────────────────
q9 = run_query("Average Order Value per Country", """
    SELECT country,
           ROUND(SUM(revenue) / COUNT(DISTINCT invoice), 2) AS avg_order_value,
           COUNT(DISTINCT invoice) AS total_orders
    FROM retail
    GROUP BY country
    HAVING total_orders >= 50
    ORDER BY avg_order_value DESC
    LIMIT 10
""")

# ── Q10: Monthly revenue YoY comparison ───────────────────────
q10 = run_query("Monthly Revenue YoY (2009 vs 2010 vs 2011)", """
    SELECT month, month_name,
           ROUND(SUM(CASE WHEN year = 2009 THEN revenue ELSE 0 END), 2) AS rev_2009,
           ROUND(SUM(CASE WHEN year = 2010 THEN revenue ELSE 0 END), 2) AS rev_2010,
           ROUND(SUM(CASE WHEN year = 2011 THEN revenue ELSE 0 END), 2) AS rev_2011
    FROM retail
    GROUP BY month, month_name
    ORDER BY month
""")

print("\n\nAll 10 queries complete!")
conn.close()

import pandas as pd
import sqlite3

path = r"C:\Users\dell\Downloads\retail_clean.csv"
df = pd.read_csv(path, parse_dates=["invoicedate"])
conn = sqlite3.connect(":memory:")
df.to_sql("retail", conn, index=False, if_exists="replace")
print("Data loaded into SQLite | Rows:", len(df))

queries = {
    "Q1_Revenue_by_Year": "SELECT year, ROUND(SUM(revenue),2) AS total_revenue, COUNT(DISTINCT invoice) AS total_orders, COUNT(DISTINCT customer_id) AS unique_customers FROM retail GROUP BY year ORDER BY year",
    "Q2_Monthly_Trend": "SELECT year, month, month_name, ROUND(SUM(revenue),2) AS monthly_revenue, COUNT(DISTINCT invoice) AS orders FROM retail GROUP BY year, month, month_name ORDER BY year, month",
    "Q3_Top_Countries": "SELECT country, ROUND(SUM(revenue),2) AS total_revenue, COUNT(DISTINCT customer_id) AS unique_customers, COUNT(DISTINCT invoice) AS total_orders FROM retail GROUP BY country ORDER BY total_revenue DESC LIMIT 10",
    "Q4_Top_Products_Revenue": "SELECT stockcode, description, ROUND(SUM(revenue),2) AS total_revenue, ROUND(SUM(quantity),0) AS units_sold FROM retail GROUP BY stockcode, description ORDER BY total_revenue DESC LIMIT 10",
    "Q5_Top_Products_Quantity": "SELECT stockcode, description, ROUND(SUM(quantity),0) AS units_sold, ROUND(SUM(revenue),2) AS total_revenue FROM retail GROUP BY stockcode, description ORDER BY units_sold DESC LIMIT 10",
    "Q6_Top_Customers": "SELECT customer_id, ROUND(SUM(revenue),2) AS total_spent, COUNT(DISTINCT invoice) AS total_orders, ROUND(SUM(revenue)/COUNT(DISTINCT invoice),2) AS avg_order_value FROM retail GROUP BY customer_id ORDER BY total_spent DESC LIMIT 10",
    "Q7_Revenue_by_Quarter": "SELECT year, quarter, ROUND(SUM(revenue),2) AS quarterly_revenue, COUNT(DISTINCT invoice) AS orders FROM retail GROUP BY year, quarter ORDER BY year, quarter",
    "Q8_Customers_by_Country": "SELECT country, COUNT(DISTINCT customer_id) AS unique_customers, COUNT(DISTINCT invoice) AS total_orders FROM retail GROUP BY country ORDER BY unique_customers DESC LIMIT 15",
    "Q9_Avg_Order_Value": "SELECT country, ROUND(SUM(revenue)/COUNT(DISTINCT invoice),2) AS avg_order_value, COUNT(DISTINCT invoice) AS total_orders FROM retail GROUP BY country HAVING total_orders >= 50 ORDER BY avg_order_value DESC LIMIT 10",
    "Q10_YoY_Comparison": "SELECT month, month_name, ROUND(SUM(CASE WHEN year=2009 THEN revenue ELSE 0 END),2) AS rev_2009, ROUND(SUM(CASE WHEN year=2010 THEN revenue ELSE 0 END),2) AS rev_2010, ROUND(SUM(CASE WHEN year=2011 THEN revenue ELSE 0 END),2) AS rev_2011 FROM retail GROUP BY month, month_name ORDER BY month"
}

output = r"C:\Users\dell\Downloads\retail_sql_results.xlsx"

with pd.ExcelWriter(output, engine="openpyxl") as writer:
    for sheet_name, sql in queries.items():
        result = pd.read_sql_query(sql, conn)
        result.to_excel(writer, sheet_name=sheet_name, index=False)
        print("Done:", sheet_name, "| Rows:", len(result))

print("\nExcel exported successfully!")
print("Saved to:", output)
conn.close()