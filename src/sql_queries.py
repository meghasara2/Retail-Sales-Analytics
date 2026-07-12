# ===================================================================
# SQL Queries for Business Analysis
# ===================================================================
#
# This module contains SQL queries that answer business questions
# from the Superstore Sales Dataset.
#
# We use SQLite (in-memory) via SQLAlchemy to run SQL queries
# directly on the Pandas DataFrame. This demonstrates SQL skills
# alongside Python -- a key requirement for Analyst roles.
#
# Why SQL matters:
#   - Most companies store data in relational databases
#   - SQL is the universal language for data querying
#   - Demonstrating both Python AND SQL skills doubles your value
#   - Interview questions often require writing SQL queries
# ===================================================================

import pandas as pd
from sqlalchemy import create_engine, text
import sys

# Fix Unicode output on Windows terminals
sys.stdout.reconfigure(encoding='utf-8')


def setup_sql_engine(df):
    """
    Create an in-memory SQLite database and load the DataFrame into it.

    How this works:
        1. SQLAlchemy creates a temporary SQLite database in memory
        2. We load our Pandas DataFrame into a SQL table called 'sales'
        3. Now we can run SQL queries against this table

    Parameters:
        df (pd.DataFrame): The cleaned dataset.

    Returns:
        engine: SQLAlchemy database engine for executing queries.
    """
    # 'sqlite:///:memory:' creates a database in RAM (not on disk)
    engine = create_engine('sqlite:///:memory:')

    # to_sql() converts a DataFrame to a SQL table
    # if_exists='replace' overwrites the table if it already exists
    # index=False prevents adding the DataFrame index as a column
    df.to_sql('sales', engine, if_exists='replace', index=False)

    return engine


def run_query(engine, query_name, query):
    """
    Execute a SQL query and return the results as a DataFrame.

    Parameters:
        engine: SQLAlchemy database engine.
        query_name (str): Descriptive name of the query.
        query (str): The SQL query string.

    Returns:
        pd.DataFrame: Query results.
    """
    print(f"\n{'=' * 70}")
    print(f"  SQL QUERY: {query_name}")
    print(f"{'=' * 70}")
    print(f"\n  Query:\n  {query.strip()}")

    # pd.read_sql() executes the query and returns results as DataFrame
    result = pd.read_sql(text(query), engine)

    print(f"\n  Results ({len(result)} rows):")
    print("  " + "-" * 60)
    print(result.to_string(index=False))

    return result


def run_all_sql_queries(df):
    """
    Execute all business SQL queries and return results.

    This function runs 10 SQL queries that answer key business
    questions, demonstrating SQL proficiency for data analysis.

    Parameters:
        df (pd.DataFrame): Cleaned dataset from clean_data().

    Returns:
        dict: Dictionary of all query results.
    """

    print("\n" + "#" * 70)
    print("         SQL-BASED BUSINESS ANALYSIS")
    print("#" * 70)
    print("\n  Setting up in-memory SQLite database...")

    # Step 1: Set up the SQL engine and load data
    engine = setup_sql_engine(df)
    print("  [OK] Database ready. Table 'sales' loaded with "
          f"{len(df):,} records.\n")

    results = {}

    # =================================================================
    # QUERY 1: Total Revenue, Profit, and Orders by Category
    # =================================================================
    # Business Question: Which categories drive the most business?
    # SQL Concepts: GROUP BY, aggregate functions, ORDER BY, ROUND
    # =================================================================
    q1 = """
    SELECT
        Category,
        COUNT(DISTINCT "Order ID") AS Total_Orders,
        ROUND(SUM(Sales), 2) AS Total_Revenue,
        ROUND(SUM(Profit), 2) AS Total_Profit,
        ROUND(AVG(Discount) * 100, 1) AS Avg_Discount_Pct,
        ROUND(SUM(Profit) / SUM(Sales) * 100, 1) AS Profit_Margin_Pct
    FROM sales
    GROUP BY Category
    ORDER BY Total_Revenue DESC
    """
    results['q1'] = run_query(engine, "Revenue & Profit by Category", q1)

    # =================================================================
    # QUERY 2: Top 10 Most Profitable Sub-Categories
    # =================================================================
    # SQL Concepts: GROUP BY, HAVING, LIMIT, multiple aggregations
    # =================================================================
    q2 = """
    SELECT
        "Sub-Category",
        Category,
        COUNT(*) AS Order_Lines,
        ROUND(SUM(Sales), 2) AS Total_Sales,
        ROUND(SUM(Profit), 2) AS Total_Profit,
        ROUND(SUM(Profit) / SUM(Sales) * 100, 1) AS Profit_Margin
    FROM sales
    GROUP BY "Sub-Category", Category
    ORDER BY Total_Profit DESC
    LIMIT 10
    """
    results['q2'] = run_query(engine, "Top 10 Most Profitable Sub-Categories", q2)

    # =================================================================
    # QUERY 3: Loss-Making Sub-Categories
    # =================================================================
    # Business Question: Which sub-categories should be discontinued?
    # SQL Concepts: HAVING clause for filtering aggregated results
    # =================================================================
    q3 = """
    SELECT
        "Sub-Category",
        Category,
        COUNT(*) AS Order_Lines,
        ROUND(SUM(Sales), 2) AS Total_Sales,
        ROUND(SUM(Profit), 2) AS Total_Loss,
        ROUND(AVG(Discount) * 100, 1) AS Avg_Discount_Pct
    FROM sales
    GROUP BY "Sub-Category", Category
    HAVING SUM(Profit) < 0
    ORDER BY Total_Loss ASC
    """
    results['q3'] = run_query(engine, "Loss-Making Sub-Categories", q3)

    # =================================================================
    # QUERY 4: Regional Performance Ranking
    # =================================================================
    # SQL Concepts: GROUP BY, calculated fields, ORDER BY
    # =================================================================
    q4 = """
    SELECT
        Region,
        COUNT(DISTINCT "Order ID") AS Total_Orders,
        COUNT(DISTINCT "Customer ID") AS Unique_Customers,
        ROUND(SUM(Sales), 2) AS Total_Sales,
        ROUND(SUM(Profit), 2) AS Total_Profit,
        ROUND(SUM(Sales) / COUNT(DISTINCT "Customer ID"), 2) AS Revenue_Per_Customer
    FROM sales
    GROUP BY Region
    ORDER BY Total_Profit DESC
    """
    results['q4'] = run_query(engine, "Regional Performance Ranking", q4)

    # =================================================================
    # QUERY 5: Monthly Sales Trend (All Years)
    # =================================================================
    # SQL Concepts: Date extraction, GROUP BY multiple columns
    # =================================================================
    q5 = """
    SELECT
        "Order Year" AS Year,
        "Order Month" AS Month,
        "Month Name",
        COUNT(DISTINCT "Order ID") AS Orders,
        ROUND(SUM(Sales), 2) AS Total_Sales,
        ROUND(SUM(Profit), 2) AS Total_Profit
    FROM sales
    GROUP BY "Order Year", "Order Month", "Month Name"
    ORDER BY "Order Year", "Order Month"
    """
    results['q5'] = run_query(engine, "Monthly Sales Trend", q5)

    # =================================================================
    # QUERY 6: Year-over-Year Performance
    # =================================================================
    # Business Question: Is the business growing?
    # SQL Concepts: GROUP BY, aggregate functions
    # =================================================================
    q6 = """
    SELECT
        "Order Year" AS Year,
        COUNT(DISTINCT "Order ID") AS Total_Orders,
        COUNT(DISTINCT "Customer ID") AS Active_Customers,
        ROUND(SUM(Sales), 2) AS Total_Sales,
        ROUND(SUM(Profit), 2) AS Total_Profit,
        ROUND(SUM(Quantity), 0) AS Total_Quantity
    FROM sales
    GROUP BY "Order Year"
    ORDER BY "Order Year"
    """
    results['q6'] = run_query(engine, "Year-over-Year Performance", q6)

    # =================================================================
    # QUERY 7: Top 10 Customers by Revenue
    # =================================================================
    # SQL Concepts: GROUP BY, ORDER BY DESC, LIMIT
    # =================================================================
    q7 = """
    SELECT
        "Customer ID",
        "Customer Name",
        Segment,
        COUNT(DISTINCT "Order ID") AS Total_Orders,
        ROUND(SUM(Sales), 2) AS Total_Revenue,
        ROUND(SUM(Profit), 2) AS Total_Profit,
        ROUND(AVG(Sales), 2) AS Avg_Order_Value
    FROM sales
    GROUP BY "Customer ID", "Customer Name", Segment
    ORDER BY Total_Revenue DESC
    LIMIT 10
    """
    results['q7'] = run_query(engine, "Top 10 Customers by Revenue", q7)

    # =================================================================
    # QUERY 8: Discount Impact Analysis
    # =================================================================
    # Business Question: At what discount level do we start losing money?
    # SQL Concepts: CASE WHEN (conditional logic), GROUP BY
    # =================================================================
    q8 = """
    SELECT
        CASE
            WHEN Discount = 0 THEN 'No Discount'
            WHEN Discount <= 0.1 THEN '1-10%'
            WHEN Discount <= 0.2 THEN '11-20%'
            WHEN Discount <= 0.3 THEN '21-30%'
            WHEN Discount <= 0.5 THEN '31-50%'
            ELSE '51%+'
        END AS Discount_Bracket,
        COUNT(*) AS Order_Count,
        ROUND(SUM(Sales), 2) AS Total_Sales,
        ROUND(SUM(Profit), 2) AS Total_Profit,
        ROUND(AVG("Profit Margin (%)"), 1) AS Avg_Margin_Pct
    FROM sales
    GROUP BY Discount_Bracket
    ORDER BY
        CASE Discount_Bracket
            WHEN 'No Discount' THEN 1
            WHEN '1-10%' THEN 2
            WHEN '11-20%' THEN 3
            WHEN '21-30%' THEN 4
            WHEN '31-50%' THEN 5
            ELSE 6
        END
    """
    results['q8'] = run_query(engine, "Discount Impact Analysis", q8)

    # =================================================================
    # QUERY 9: Ship Mode Performance
    # =================================================================
    # SQL Concepts: GROUP BY, AVG, calculated fields
    # =================================================================
    q9 = """
    SELECT
        "Ship Mode",
        COUNT(*) AS Order_Lines,
        ROUND(AVG("Shipping Days"), 1) AS Avg_Ship_Days,
        ROUND(SUM(Sales), 2) AS Total_Sales,
        ROUND(SUM(Profit), 2) AS Total_Profit,
        ROUND(SUM(Profit) / SUM(Sales) * 100, 1) AS Profit_Margin_Pct
    FROM sales
    GROUP BY "Ship Mode"
    ORDER BY Total_Sales DESC
    """
    results['q9'] = run_query(engine, "Ship Mode Performance", q9)

    # =================================================================
    # QUERY 10: State-Level Top 10 by Sales
    # =================================================================
    # Business Question: Which states are the biggest markets?
    # SQL Concepts: GROUP BY, LIMIT, multiple metrics
    # =================================================================
    q10 = """
    SELECT
        State,
        Region,
        COUNT(DISTINCT "Order ID") AS Total_Orders,
        ROUND(SUM(Sales), 2) AS Total_Sales,
        ROUND(SUM(Profit), 2) AS Total_Profit,
        ROUND(SUM(Profit) / SUM(Sales) * 100, 1) AS Profit_Margin
    FROM sales
    GROUP BY State, Region
    ORDER BY Total_Sales DESC
    LIMIT 10
    """
    results['q10'] = run_query(engine, "Top 10 States by Sales", q10)

    # =================================================================
    # SUMMARY
    # =================================================================
    print("\n" + "#" * 70)
    print("   [DONE] SQL ANALYSIS COMPLETE: 10 queries executed successfully!")
    print("#" * 70)

    return results


# ===================================================================
# Standalone Execution (for testing this module independently)
# ===================================================================
if __name__ == "__main__":
    print("This module is designed to be imported by analysis.py")
    print("Run 'python src/analysis.py' to execute the full pipeline.")
