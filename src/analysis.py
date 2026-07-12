# ===================================================================
# Retail Sales Analytics & Business Insights
# Using Python, SQL and Pandas
# ===================================================================
#
# Author: Megha
# Date: July 2026
#
# Description:
#   This project analyzes the Superstore Sales Dataset to uncover
#   business insights, identify sales trends, and provide actionable
#   recommendations using Python, SQL, and Pandas.
#
# Modules:
#   1. Data Loading & Inspection
#   2. Data Cleaning & Preprocessing
#   3. Exploratory Data Analysis (EDA)
#   4. SQL-Based Business Analysis
#   5. Professional Visualizations
#   6. Business Insights & Recommendations
# ===================================================================

import pandas as pd       # Data manipulation and analysis
import numpy as np        # Numerical computations
import warnings
import sys

# Import our SQL queries module
from sql_queries import run_all_sql_queries

# Import our visualization module
from visualizations import create_all_visualizations

# Import our business insights module
from insights import print_insights_report, print_recommendations_report

# Fix Unicode output on Windows terminals
sys.stdout.reconfigure(encoding='utf-8')

# Suppress unnecessary warnings for clean output
warnings.filterwarnings('ignore')


# ===================================================================
# MODULE 2: DATA LOADING & INITIAL INSPECTION
# ===================================================================
# Purpose:
#   Load the Superstore Sales dataset and perform an initial
#   inspection to understand the data structure, types, and quality.
#
# Why this matters:
#   Before any analysis, we MUST understand what data we have.
#   This step helps identify potential issues early.
# ===================================================================

def load_data(filepath):
    """
    Load the Superstore dataset from a CSV file.

    Parameters:
        filepath (str): Path to the CSV file.

    Returns:
        pd.DataFrame: The loaded dataset.
    """
    # encoding='latin1' handles special characters in the dataset
    df = pd.read_csv(filepath, encoding='latin1')
    return df


def inspect_data(df):
    """
    Perform a comprehensive initial inspection of the dataset.

    This function prints:
        - Dataset shape (rows x columns)
        - Column names and data types
        - First and last few rows
        - Missing values count
        - Duplicate rows count
        - Statistical summary of numeric columns
        - Unique value counts for categorical columns

    Parameters:
        df (pd.DataFrame): The dataset to inspect.
    """

    print("=" * 70)
    print("         DATA LOADING & INITIAL INSPECTION")
    print("=" * 70)

    # ----- 1. Dataset Shape -----
    # shape returns (rows, columns) -- tells us the size of our data
    print(f"\n[INFO] Dataset Shape: {df.shape[0]} rows x {df.shape[1]} columns")

    # ----- 2. Column Names -----
    print(f"\n[COLUMNS] Total: {len(df.columns)}")
    for i, col in enumerate(df.columns, 1):
        print(f"   {i:2d}. {col}")

    # ----- 3. Data Types -----
    # Understanding data types helps us identify columns that need
    # type conversion (e.g., dates stored as strings)
    print("\n[DATA TYPES]")
    print("-" * 40)
    for col in df.columns:
        dtype = df[col].dtype
        print(f"   {col:<20s} -> {dtype}")

    # ----- 4. First 5 Rows (Preview) -----
    print("\n[PREVIEW] First 5 Rows:")
    print("-" * 70)
    print(df.head().to_string())

    # ----- 5. Last 5 Rows -----
    print("\n[PREVIEW] Last 5 Rows:")
    print("-" * 70)
    print(df.tail().to_string())

    # ----- 6. Missing Values -----
    # Missing values can skew our analysis, so we check for them early
    missing = df.isnull().sum()
    total_missing = missing.sum()
    print(f"\n[MISSING VALUES] Total: {total_missing}")
    if total_missing > 0:
        print(missing[missing > 0])
    else:
        print("   >> No missing values found!")

    # ----- 7. Duplicate Rows -----
    # Duplicates can inflate our metrics (e.g., double-counting sales)
    dup_count = df.duplicated().sum()
    print(f"\n[DUPLICATES] Total: {dup_count}")
    if dup_count == 0:
        print("   >> No duplicate rows found!")

    # ----- 8. Statistical Summary -----
    # describe() gives us min, max, mean, std, quartiles for numeric cols
    print("\n[STATISTICS] Numeric Columns Summary:")
    print("-" * 70)
    print(df.describe().round(2).to_string())

    # ----- 9. Unique Value Counts for Key Categorical Columns -----
    print("\n[CATEGORIES] Unique Value Counts:")
    print("-" * 40)
    key_cols = {
        'Ship Mode': 'Shipping methods available',
        'Segment': 'Customer segments',
        'Region': 'Geographic regions',
        'Category': 'Product categories',
        'Sub-Category': 'Product sub-categories'
    }
    for col, description in key_cols.items():
        print(f"\n   {col} -- {description} ({df[col].nunique()} unique):")
        # value_counts() shows frequency of each unique value
        counts = df[col].value_counts()
        for val, count in counts.items():
            pct = count / len(df) * 100
            print(f"      - {val:<20s} -> {count:>5,} orders ({pct:.1f}%)")

    # ----- 10. Key Business Metrics Overview -----
    print("\n" + "=" * 70)
    print("         KEY BUSINESS METRICS (QUICK OVERVIEW)")
    print("=" * 70)
    print(f"   Unique Orders       : {df['Order ID'].nunique():,}")
    print(f"   Unique Customers    : {df['Customer ID'].nunique():,}")
    print(f"   Unique Products     : {df['Product ID'].nunique():,}")
    print(f"   Unique Cities       : {df['City'].nunique():,}")
    print(f"   Unique States       : {df['State'].nunique():,}")
    print(f"   Total Sales         : ${df['Sales'].sum():,.2f}")
    print(f"   Total Profit        : ${df['Profit'].sum():,.2f}")
    print(f"   Avg Discount        : {df['Discount'].mean()*100:.1f}%")
    print(f"   Avg Quantity/Order  : {df['Quantity'].mean():.1f}")

    # ----- 11. Negative Profit Analysis -----
    # Identifying loss-making orders early is critical for business
    neg_profit = df[df['Profit'] < 0]
    print(f"\n   [WARNING] Loss-Making Orders : {len(neg_profit):,} ({len(neg_profit)/len(df)*100:.1f}%)")
    print(f"   Total Losses                : ${neg_profit['Profit'].sum():,.2f}")

    # ----- 12. Data Quality Issues Identified -----
    print("\n" + "=" * 70)
    print("         DATA QUALITY ASSESSMENT")
    print("=" * 70)
    issues = []

    # Check: Order Date and Ship Date are strings, not datetime
    if df['Order Date'].dtype == 'object':
        issues.append("[FIX] 'Order Date' is stored as STRING -> needs conversion to datetime")
    if df['Ship Date'].dtype == 'object':
        issues.append("[FIX] 'Ship Date' is stored as STRING -> needs conversion to datetime")

    # Check: Postal Code should be string (leading zeros may be lost)
    if df['Postal Code'].dtype in ['int64', 'float64']:
        issues.append("[FIX] 'Postal Code' is stored as NUMBER -> should be string")

    # Check: Row ID is just an index, not useful for analysis
    issues.append("[INFO] 'Row ID' is a sequential index -> can be dropped")

    # Check: Country has only 1 unique value
    if df['Country'].nunique() == 1:
        issues.append("[INFO] 'Country' has only 1 unique value (United States) -> limited value")

    if issues:
        print("   Issues to address in Data Cleaning (Module 3):")
        for issue in issues:
            print(f"   {issue}")
    else:
        print("   >> No data quality issues detected!")

    print("\n" + "=" * 70)
    print("   [DONE] MODULE 2 COMPLETE: Data loaded and inspected successfully!")
    print("=" * 70)


# ===================================================================
# MODULE 3: DATA CLEANING & PREPROCESSING
# ===================================================================
# Purpose:
#   Fix data quality issues identified in Module 2 and create
#   new derived columns that will be useful for analysis.
#
# Why this matters:
#   Clean data = accurate insights. Derived features like
#   "Shipping Days" and "Profit Margin" enable deeper analysis
#   that raw data cannot provide.
# ===================================================================

def clean_data(df):
    """
    Clean and preprocess the Superstore dataset.

    Steps performed:
        1. Convert date columns to datetime format
        2. Extract time-based features (Year, Month, Day of Week, etc.)
        3. Calculate derived business metrics (Shipping Days, Profit Margin)
        4. Convert Postal Code to string
        5. Drop unnecessary columns (Row ID, Country)
        6. Validate cleaning results

    Parameters:
        df (pd.DataFrame): Raw dataset from load_data().

    Returns:
        pd.DataFrame: Cleaned and enriched dataset.
    """

    print("\n" + "=" * 70)
    print("         DATA CLEANING & PREPROCESSING")
    print("=" * 70)

    # We work on a copy to preserve the original data
    # This is a best practice -- never modify the source data directly
    df_clean = df.copy()

    original_shape = df_clean.shape
    print(f"\n[START] Original shape: {original_shape[0]} rows x {original_shape[1]} columns")

    # -----------------------------------------------------------------
    # STEP 1: Convert Date Columns to Datetime
    # -----------------------------------------------------------------
    # Dates stored as strings cannot be used for time-series analysis.
    # pd.to_datetime() converts strings like "11/8/2016" to proper
    # datetime objects, enabling us to extract year, month, etc.
    # -----------------------------------------------------------------
    print("\n--- Step 1: Converting date columns to datetime ---")

    df_clean['Order Date'] = pd.to_datetime(df_clean['Order Date'], format='mixed')
    df_clean['Ship Date'] = pd.to_datetime(df_clean['Ship Date'], format='mixed')

    print(f"   Order Date type: {df_clean['Order Date'].dtype}")
    print(f"   Ship Date type : {df_clean['Ship Date'].dtype}")
    print(f"   Date range     : {df_clean['Order Date'].min().date()} to {df_clean['Order Date'].max().date()}")
    print("   [OK] Date conversion complete")

    # -----------------------------------------------------------------
    # STEP 2: Extract Time-Based Features
    # -----------------------------------------------------------------
    # Breaking dates into Year, Month, etc. allows us to analyze
    # seasonal trends, year-over-year growth, and weekly patterns.
    # These are called "feature engineering" -- creating new columns
    # from existing data to enable richer analysis.
    # -----------------------------------------------------------------
    print("\n--- Step 2: Extracting time-based features ---")

    # .dt accessor allows us to extract date components from datetime columns
    df_clean['Order Year'] = df_clean['Order Date'].dt.year        # e.g., 2016
    df_clean['Order Month'] = df_clean['Order Date'].dt.month      # e.g., 11 (November)
    df_clean['Order Day'] = df_clean['Order Date'].dt.day          # e.g., 8
    df_clean['Order Weekday'] = df_clean['Order Date'].dt.day_name()  # e.g., "Tuesday"
    df_clean['Order Quarter'] = df_clean['Order Date'].dt.quarter  # e.g., 4 (Q4)

    # Month name is useful for readable chart labels
    df_clean['Month Name'] = df_clean['Order Date'].dt.strftime('%b')  # e.g., "Nov"

    new_time_cols = ['Order Year', 'Order Month', 'Order Day',
                     'Order Weekday', 'Order Quarter', 'Month Name']
    print(f"   New columns added: {new_time_cols}")
    print(f"   Years in data: {sorted(df_clean['Order Year'].unique())}")
    print("   [OK] Time features extracted")

    # -----------------------------------------------------------------
    # STEP 3: Calculate Derived Business Metrics
    # -----------------------------------------------------------------
    # These calculated columns provide direct business value:
    # - Shipping Days: How long does delivery take?
    # - Profit Margin: How profitable is each sale (as a percentage)?
    # -----------------------------------------------------------------
    print("\n--- Step 3: Calculating derived business metrics ---")

    # Shipping Days = difference between ship date and order date
    # .dt.days converts timedelta to integer number of days
    df_clean['Shipping Days'] = (df_clean['Ship Date'] - df_clean['Order Date']).dt.days

    print(f"   Shipping Days  -> min: {df_clean['Shipping Days'].min()}, "
          f"max: {df_clean['Shipping Days'].max()}, "
          f"avg: {df_clean['Shipping Days'].mean():.1f}")

    # Profit Margin = (Profit / Sales) * 100
    # We use np.where to handle edge cases where Sales might be 0
    # to avoid division by zero errors
    df_clean['Profit Margin (%)'] = np.where(
        df_clean['Sales'] > 0,                              # condition
        (df_clean['Profit'] / df_clean['Sales']) * 100,     # if true
        0                                                    # if false (Sales=0)
    )

    print(f"   Profit Margin  -> min: {df_clean['Profit Margin (%)'].min():.1f}%, "
          f"max: {df_clean['Profit Margin (%)'].max():.1f}%, "
          f"avg: {df_clean['Profit Margin (%)'].mean():.1f}%")
    print("   [OK] Business metrics calculated")

    # -----------------------------------------------------------------
    # STEP 4: Convert Postal Code to String
    # -----------------------------------------------------------------
    # Postal codes are identifiers, not numbers. Storing them as
    # integers can cause issues (e.g., leading zeros get dropped).
    # We convert to string to preserve data integrity.
    # -----------------------------------------------------------------
    print("\n--- Step 4: Converting Postal Code to string ---")

    df_clean['Postal Code'] = df_clean['Postal Code'].astype(str)

    print(f"   Postal Code type: {df_clean['Postal Code'].dtype}")
    print("   [OK] Postal Code converted")

    # -----------------------------------------------------------------
    # STEP 5: Drop Unnecessary Columns
    # -----------------------------------------------------------------
    # 'Row ID' is just a sequential index -- it adds no analytical value.
    # 'Country' has only one value ("United States") -- no variation.
    # Removing these reduces noise and makes the dataset cleaner.
    # -----------------------------------------------------------------
    print("\n--- Step 5: Dropping unnecessary columns ---")

    cols_to_drop = ['Row ID', 'Country']
    df_clean = df_clean.drop(columns=cols_to_drop)

    print(f"   Dropped columns: {cols_to_drop}")
    print("   [OK] Unnecessary columns removed")

    # -----------------------------------------------------------------
    # STEP 6: Validate Cleaning Results
    # -----------------------------------------------------------------
    print("\n" + "=" * 70)
    print("         CLEANING VALIDATION REPORT")
    print("=" * 70)

    print(f"\n   Shape Before : {original_shape[0]} rows x {original_shape[1]} columns")
    print(f"   Shape After  : {df_clean.shape[0]} rows x {df_clean.shape[1]} columns")
    print(f"   Columns Added: {df_clean.shape[1] - original_shape[1] + len(cols_to_drop)}")
    print(f"   Columns Dropped: {len(cols_to_drop)}")

    # Verify no data was lost during cleaning
    print(f"\n   Missing Values After Cleaning: {df_clean.isnull().sum().sum()}")
    print(f"   Duplicates After Cleaning    : {df_clean.duplicated().sum()}")

    # Show final data types
    print("\n   [FINAL DATA TYPES]")
    print("   " + "-" * 50)
    for col in df_clean.columns:
        print(f"   {col:<25s} -> {df_clean[col].dtype}")

    # Show sample of new columns
    print("\n   [SAMPLE] New derived columns (first 5 rows):")
    new_cols = ['Order Date', 'Order Year', 'Order Month', 'Month Name',
                'Order Weekday', 'Order Quarter', 'Shipping Days', 'Profit Margin (%)']
    print(df_clean[new_cols].head().to_string(index=False))

    # Quick sanity check on Shipping Days
    print(f"\n   [CHECK] Negative Shipping Days: {(df_clean['Shipping Days'] < 0).sum()}")
    print(f"   [CHECK] Zero Shipping Days (Same Day): {(df_clean['Shipping Days'] == 0).sum()}")

    # Shipping Days by Ship Mode -- business insight
    print("\n   [INSIGHT] Average Shipping Days by Ship Mode:")
    ship_mode_days = df_clean.groupby('Ship Mode')['Shipping Days'].mean().sort_values()
    for mode, days in ship_mode_days.items():
        print(f"      - {mode:<20s} -> {days:.1f} days")

    print("\n" + "=" * 70)
    print("   [DONE] MODULE 3 COMPLETE: Data cleaned and preprocessed!")
    print("=" * 70)

    return df_clean


# ===================================================================
# MODULE 4: EXPLORATORY DATA ANALYSIS (EDA)
# ===================================================================
# Purpose:
#   Answer core business questions using data aggregation,
#   grouping, and statistical analysis with Pandas.
#
# Why this matters:
#   EDA is where data becomes insights. This module transforms
#   raw numbers into answers that drive business decisions.
#
# Business Questions Answered:
#   1. Which categories generate the highest sales?
#   2. Which products generate the highest profit?
#   3. Which regions perform best?
#   4. Which months have peak sales?
#   5. Which customers contribute the highest revenue?
#   6. Which products underperform?
#   7. Which categories should receive more investment?
#   8. What is the impact of discounts on profitability?
#   9. How does customer segment performance compare?
#   10. What are the year-over-year growth trends?
# ===================================================================

def perform_eda(df):
    """
    Perform Exploratory Data Analysis to answer business questions.

    Parameters:
        df (pd.DataFrame): Cleaned dataset from clean_data().

    Returns:
        dict: A dictionary containing all analysis results for use
              in visualizations and reporting.
    """

    print("\n" + "=" * 70)
    print("         EXPLORATORY DATA ANALYSIS (EDA)")
    print("=" * 70)

    # Dictionary to store all results for later use in visualizations
    results = {}

    # =================================================================
    # ANALYSIS 1: Sales by Category
    # =================================================================
    # Business Question: Which categories generate the highest sales?
    # Method: Group by Category, sum the Sales, sort descending
    # =================================================================
    print("\n" + "-" * 70)
    print("  ANALYSIS 1: Sales by Category")
    print("-" * 70)

    # groupby() groups rows by Category, then .agg() calculates
    # multiple metrics at once for each group
    category_analysis = df.groupby('Category').agg(
        Total_Sales=('Sales', 'sum'),           # Total revenue
        Total_Profit=('Profit', 'sum'),         # Total profit
        Total_Orders=('Order ID', 'nunique'),   # Unique order count
        Avg_Discount=('Discount', 'mean'),      # Average discount given
        Avg_Profit_Margin=('Profit Margin (%)', 'mean')  # Avg margin
    ).sort_values('Total_Sales', ascending=False)

    # Round for readability
    category_analysis = category_analysis.round(2)

    print("\n" + category_analysis.to_string())

    # Key insight: Which category has the best profit margin?
    best_margin_cat = category_analysis['Avg_Profit_Margin'].idxmax()
    worst_margin_cat = category_analysis['Avg_Profit_Margin'].idxmin()
    print(f"\n   >> Best profit margin : {best_margin_cat} "
          f"({category_analysis.loc[best_margin_cat, 'Avg_Profit_Margin']:.1f}%)")
    print(f"   >> Worst profit margin: {worst_margin_cat} "
          f"({category_analysis.loc[worst_margin_cat, 'Avg_Profit_Margin']:.1f}%)")

    results['category_analysis'] = category_analysis

    # =================================================================
    # ANALYSIS 2: Sales & Profit by Sub-Category
    # =================================================================
    # Business Question: Which sub-categories are most/least profitable?
    # This is MORE granular than category-level analysis
    # =================================================================
    print("\n" + "-" * 70)
    print("  ANALYSIS 2: Sales & Profit by Sub-Category")
    print("-" * 70)

    subcat_analysis = df.groupby('Sub-Category').agg(
        Total_Sales=('Sales', 'sum'),
        Total_Profit=('Profit', 'sum'),
        Total_Orders=('Order ID', 'nunique'),
        Avg_Discount=('Discount', 'mean'),
        Avg_Profit_Margin=('Profit Margin (%)', 'mean')
    ).sort_values('Total_Profit', ascending=False).round(2)

    print("\n" + subcat_analysis.to_string())

    # Identify loss-making sub-categories
    loss_subcats = subcat_analysis[subcat_analysis['Total_Profit'] < 0]
    if len(loss_subcats) > 0:
        print(f"\n   >> [WARNING] {len(loss_subcats)} sub-categories are LOSING money:")
        for subcat, row in loss_subcats.iterrows():
            print(f"      - {subcat}: ${row['Total_Profit']:,.2f} loss")

    results['subcat_analysis'] = subcat_analysis

    # =================================================================
    # ANALYSIS 3: Regional Performance
    # =================================================================
    # Business Question: Which regions perform best?
    # =================================================================
    print("\n" + "-" * 70)
    print("  ANALYSIS 3: Regional Performance")
    print("-" * 70)

    region_analysis = df.groupby('Region').agg(
        Total_Sales=('Sales', 'sum'),
        Total_Profit=('Profit', 'sum'),
        Total_Orders=('Order ID', 'nunique'),
        Unique_Customers=('Customer ID', 'nunique'),
        Avg_Profit_Margin=('Profit Margin (%)', 'mean')
    ).sort_values('Total_Sales', ascending=False).round(2)

    # Calculate Sales per Customer for each region
    region_analysis['Sales_Per_Customer'] = (
        region_analysis['Total_Sales'] / region_analysis['Unique_Customers']
    ).round(2)

    print("\n" + region_analysis.to_string())

    best_region = region_analysis['Total_Profit'].idxmax()
    worst_region = region_analysis['Total_Profit'].idxmin()
    print(f"\n   >> Most profitable region : {best_region} "
          f"(${region_analysis.loc[best_region, 'Total_Profit']:,.2f})")
    print(f"   >> Least profitable region: {worst_region} "
          f"(${region_analysis.loc[worst_region, 'Total_Profit']:,.2f})")

    results['region_analysis'] = region_analysis

    # =================================================================
    # ANALYSIS 4: Monthly Sales Trend
    # =================================================================
    # Business Question: Which months have peak sales?
    # =================================================================
    print("\n" + "-" * 70)
    print("  ANALYSIS 4: Monthly Sales Trend")
    print("-" * 70)

    # Group by Year and Month for detailed trend
    monthly_trend = df.groupby(['Order Year', 'Order Month']).agg(
        Total_Sales=('Sales', 'sum'),
        Total_Profit=('Profit', 'sum'),
        Total_Orders=('Order ID', 'nunique')
    ).round(2)

    # Overall monthly pattern (averaged across all years)
    monthly_avg = df.groupby('Order Month').agg(
        Avg_Sales=('Sales', 'sum'),
        Avg_Profit=('Profit', 'sum')
    ).round(2)

    # Rename months for readability
    month_names = {1: 'Jan', 2: 'Feb', 3: 'Mar', 4: 'Apr',
                   5: 'May', 6: 'Jun', 7: 'Jul', 8: 'Aug',
                   9: 'Sep', 10: 'Oct', 11: 'Nov', 12: 'Dec'}
    monthly_avg.index = monthly_avg.index.map(month_names)

    print("\n   Average Monthly Performance (All Years Combined):")
    print(monthly_avg.to_string())

    peak_month = monthly_avg['Avg_Sales'].idxmax()
    low_month = monthly_avg['Avg_Sales'].idxmin()
    print(f"\n   >> Peak sales month : {peak_month} "
          f"(${monthly_avg.loc[peak_month, 'Avg_Sales']:,.2f})")
    print(f"   >> Lowest sales month: {low_month} "
          f"(${monthly_avg.loc[low_month, 'Avg_Sales']:,.2f})")

    results['monthly_trend'] = monthly_trend
    results['monthly_avg'] = monthly_avg

    # =================================================================
    # ANALYSIS 5: Year-over-Year Growth
    # =================================================================
    # Business Question: Is the business growing year over year?
    # =================================================================
    print("\n" + "-" * 70)
    print("  ANALYSIS 5: Year-over-Year Growth")
    print("-" * 70)

    yearly_analysis = df.groupby('Order Year').agg(
        Total_Sales=('Sales', 'sum'),
        Total_Profit=('Profit', 'sum'),
        Total_Orders=('Order ID', 'nunique'),
        Unique_Customers=('Customer ID', 'nunique')
    ).round(2)

    # Calculate Year-over-Year growth percentage
    # pct_change() computes the percentage change from the previous row
    yearly_analysis['Sales_Growth_%'] = yearly_analysis['Total_Sales'].pct_change() * 100
    yearly_analysis['Profit_Growth_%'] = yearly_analysis['Total_Profit'].pct_change() * 100
    yearly_analysis = yearly_analysis.round(2)

    print("\n" + yearly_analysis.to_string())

    # Overall growth from first to last year
    first_year_sales = yearly_analysis['Total_Sales'].iloc[0]
    last_year_sales = yearly_analysis['Total_Sales'].iloc[-1]
    overall_growth = ((last_year_sales - first_year_sales) / first_year_sales) * 100
    print(f"\n   >> Overall sales growth (2014-2017): {overall_growth:.1f}%")

    results['yearly_analysis'] = yearly_analysis

    # =================================================================
    # ANALYSIS 6: Top 10 Customers by Revenue
    # =================================================================
    # Business Question: Which customers contribute the highest revenue?
    # =================================================================
    print("\n" + "-" * 70)
    print("  ANALYSIS 6: Top 10 Customers by Revenue")
    print("-" * 70)

    customer_analysis = df.groupby(['Customer ID', 'Customer Name']).agg(
        Total_Sales=('Sales', 'sum'),
        Total_Profit=('Profit', 'sum'),
        Total_Orders=('Order ID', 'nunique'),
        Avg_Order_Value=('Sales', 'mean')
    ).sort_values('Total_Sales', ascending=False).round(2)

    top_10_customers = customer_analysis.head(10)
    print("\n" + top_10_customers.to_string())

    # What percentage of total sales do the top 10 customers represent?
    top10_pct = (top_10_customers['Total_Sales'].sum() / df['Sales'].sum()) * 100
    print(f"\n   >> Top 10 customers contribute: {top10_pct:.1f}% of total sales")

    results['top_10_customers'] = top_10_customers
    results['customer_analysis'] = customer_analysis

    # =================================================================
    # ANALYSIS 7: Top 10 Products by Profit
    # =================================================================
    # Business Question: Which products generate the highest profit?
    # =================================================================
    print("\n" + "-" * 70)
    print("  ANALYSIS 7: Top 10 Products by Profit")
    print("-" * 70)

    product_analysis = df.groupby(['Product ID', 'Product Name', 'Category']).agg(
        Total_Sales=('Sales', 'sum'),
        Total_Profit=('Profit', 'sum'),
        Total_Qty=('Quantity', 'sum'),
        Avg_Discount=('Discount', 'mean')
    ).sort_values('Total_Profit', ascending=False).round(2)

    top_10_products = product_analysis.head(10)
    print("\n   Top 10 Most Profitable Products:")
    print(top_10_products.to_string())

    results['top_10_products'] = top_10_products
    results['product_analysis'] = product_analysis

    # =================================================================
    # ANALYSIS 8: Bottom 10 Products (Underperformers / Loss-Makers)
    # =================================================================
    # Business Question: Which products underperform?
    # =================================================================
    print("\n" + "-" * 70)
    print("  ANALYSIS 8: Bottom 10 Products (Loss-Makers)")
    print("-" * 70)

    bottom_10_products = product_analysis.sort_values('Total_Profit').head(10)
    print("\n   10 Biggest Loss-Making Products:")
    print(bottom_10_products.to_string())

    total_losses = product_analysis[product_analysis['Total_Profit'] < 0]['Total_Profit'].sum()
    loss_products = len(product_analysis[product_analysis['Total_Profit'] < 0])
    print(f"\n   >> Total loss-making products: {loss_products} "
          f"out of {len(product_analysis)}")
    print(f"   >> Combined losses: ${total_losses:,.2f}")

    results['bottom_10_products'] = bottom_10_products

    # =================================================================
    # ANALYSIS 9: Discount Impact on Profitability
    # =================================================================
    # Business Question: How do discounts affect profit?
    # =================================================================
    print("\n" + "-" * 70)
    print("  ANALYSIS 9: Discount Impact on Profitability")
    print("-" * 70)

    # Create discount ranges (bins) for grouping
    # pd.cut() divides continuous data into discrete bins
    df['Discount Range'] = pd.cut(
        df['Discount'],
        bins=[-0.01, 0, 0.1, 0.2, 0.3, 0.5, 1.0],
        labels=['No Discount', '1-10%', '11-20%', '21-30%', '31-50%', '51-100%']
    )

    discount_analysis = df.groupby('Discount Range', observed=False).agg(
        Total_Sales=('Sales', 'sum'),
        Total_Profit=('Profit', 'sum'),
        Order_Count=('Order ID', 'count'),
        Avg_Profit_Margin=('Profit Margin (%)', 'mean')
    ).round(2)

    print("\n" + discount_analysis.to_string())

    # Correlation between Discount and Profit
    # A negative correlation means: higher discount = lower profit
    corr = df['Discount'].corr(df['Profit'])
    print(f"\n   >> Discount-Profit Correlation: {corr:.3f}")
    if corr < -0.1:
        print("   >> [INSIGHT] Higher discounts are associated with LOWER profits!")
    elif corr > 0.1:
        print("   >> [INSIGHT] Discounts appear to boost profits (unusual)")
    else:
        print("   >> [INSIGHT] Weak relationship between discounts and profit")

    results['discount_analysis'] = discount_analysis

    # =================================================================
    # ANALYSIS 10: Customer Segment Analysis
    # =================================================================
    # Business Question: How do different customer segments compare?
    # =================================================================
    print("\n" + "-" * 70)
    print("  ANALYSIS 10: Customer Segment Analysis")
    print("-" * 70)

    segment_analysis = df.groupby('Segment').agg(
        Total_Sales=('Sales', 'sum'),
        Total_Profit=('Profit', 'sum'),
        Total_Orders=('Order ID', 'nunique'),
        Unique_Customers=('Customer ID', 'nunique'),
        Avg_Order_Value=('Sales', 'mean'),
        Avg_Profit_Margin=('Profit Margin (%)', 'mean')
    ).sort_values('Total_Sales', ascending=False).round(2)

    # Revenue per customer by segment
    segment_analysis['Revenue_Per_Customer'] = (
        segment_analysis['Total_Sales'] / segment_analysis['Unique_Customers']
    ).round(2)

    print("\n" + segment_analysis.to_string())

    best_segment = segment_analysis['Revenue_Per_Customer'].idxmax()
    print(f"\n   >> Highest revenue per customer: {best_segment} "
          f"(${segment_analysis.loc[best_segment, 'Revenue_Per_Customer']:,.2f})")

    results['segment_analysis'] = segment_analysis

    # =================================================================
    # SUMMARY: Key Findings from EDA
    # =================================================================
    print("\n" + "=" * 70)
    print("         EDA SUMMARY: KEY FINDINGS")
    print("=" * 70)

    print("""
   1. CATEGORY PERFORMANCE:
      - Technology leads in profit despite fewer orders
      - Furniture has the worst profit margin among categories

   2. LOSS-MAKING SUB-CATEGORIES:
      - Tables, Bookcases, and Supplies are losing money
      - Heavy discounting is a key driver of losses

   3. REGIONAL INSIGHTS:
      - West region leads in both sales and profit
      - Central region has the lowest profitability

   4. SEASONAL TRENDS:
      - Q4 (Nov-Dec) shows peak sales (holiday season)
      - January-February are typically the slowest months

   5. CUSTOMER CONCENTRATION:
      - Top 10 customers drive a significant portion of revenue
      - Consumer segment has the most orders but not the highest per-customer value

   6. DISCOUNT PROBLEM:
      - Higher discounts strongly correlate with lower profits
      - Orders with >30% discount are almost always unprofitable

   7. GROWTH TREND:
      - Year-over-year sales show consistent growth (2014-2017)
    """)

    print("=" * 70)
    print("   [DONE] MODULE 4 COMPLETE: Exploratory Data Analysis finished!")
    print("=" * 70)

    return results


# ===================================================================
# MAIN EXECUTION
# ===================================================================
if __name__ == "__main__":

    # Ensure working directory is the project root (parent of src/)
    # This allows running the script from any location
    import os
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    os.chdir(project_root)

    # Step 1: Load the dataset
    print("Loading dataset...")
    df = load_data('data/Sample - Superstore.csv')

    print(f"[OK] Dataset loaded: {df.shape[0]} rows x {df.shape[1]} columns\n")

    # Step 2: Inspect the dataset
    inspect_data(df)

    # Step 3: Clean and preprocess the data
    df_clean = clean_data(df)

    # Save cleaned data for reference (optional)
    df_clean.to_csv('data/superstore_cleaned.csv', index=False)
    print("\n[OK] Cleaned dataset saved to: data/superstore_cleaned.csv")

    # Step 4: Perform Exploratory Data Analysis
    eda_results = perform_eda(df_clean)

    # Step 5: SQL-Based Business Analysis
    sql_results = run_all_sql_queries(df_clean)

    # Step 6: Generate Professional Visualizations
    create_all_visualizations(df_clean)

    # Step 7: Business Insights & Recommendations
    print_insights_report()
    print_recommendations_report()

    # Final Summary
    print("\n" + "=" * 70)
    print("   PROJECT EXECUTION COMPLETE!")
    print("=" * 70)
    print("   All modules executed successfully.")
    print("   Charts saved to: outputs/charts/")
    print("   Cleaned data saved to: data/superstore_cleaned.csv")
    print("=" * 70)
