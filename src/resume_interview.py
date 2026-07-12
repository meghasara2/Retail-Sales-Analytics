# ===================================================================
# Resume Content & Interview Preparation
# Retail Sales Analytics Project
# ===================================================================


# ===================================================================
# ATS-FRIENDLY RESUME DESCRIPTION
# ===================================================================

RESUME_PROJECT_TITLE = "Retail Sales Analytics & Business Insights | Python, SQL, Pandas"

RESUME_SUMMARY = """Analyzed 9,994 retail sales records (2014-2017) from a Superstore dataset
to identify revenue trends, loss-making products, and regional profitability gaps.
Built a complete analytics pipeline using Python, Pandas, SQL, and Matplotlib,
generating 18 data-driven insights and 10 actionable business recommendations."""

RESUME_BULLET_POINTS = [
    "Analyzed 9,994 retail transactions using Python (Pandas, NumPy) to identify sales trends, category performance, and customer segments across 4 years of data",
    "Wrote 10 SQL queries (GROUP BY, HAVING, CASE WHEN, JOINs) to answer business questions including regional profitability, discount impact analysis, and YoY growth trends",
    "Discovered that discounts above 20% destroy profitability (correlation: -0.219), with 51%+ discounts causing $76K in losses — recommended a discount cap policy",
    "Identified 304 loss-making products (16% of catalog) contributing -$77K in losses, and 3 unprofitable sub-categories (Tables, Bookcases, Supplies)",
    "Created 8 professional visualizations using Matplotlib and Seaborn, including trend analysis, profit waterfall, regional heatmaps, and discount impact charts",
    "Performed feature engineering to derive Shipping Days, Profit Margin, and temporal features (Year, Quarter, Month) for deeper time-series analysis",
    "Generated 18 business insights and 10 prioritized recommendations that could recover $135K+ in annual losses through discount policy optimization",
    "Built a modular, production-quality Python codebase with clean documentation, following software engineering best practices",
]


# ===================================================================
# INTERVIEW QUESTIONS & ANSWERS
# ===================================================================

INTERVIEW_QA = [
    {
        "question": "Tell me about your Retail Sales Analytics project.",
        "answer": """I analyzed a Superstore Sales dataset with 9,994 records spanning 2014-2017
to uncover business insights using Python, SQL, and Pandas.

The project followed a structured pipeline: data loading, cleaning, EDA, SQL analysis,
visualization, and business recommendations.

Key findings included: Technology category has 4x better margins than Furniture,
discounts above 20% destroy profitability, and 4 major states lose money despite high sales.

I generated 18 data-driven insights and 10 actionable recommendations that could
recover over $135K in annual losses."""
    },
    {
        "question": "What was the most surprising finding?",
        "answer": """The most surprising finding was the discount impact analysis. I discovered that
the company's #1 customer by revenue (Sean Miller, $25K in sales) was actually
UNPROFITABLE — losing $1,981. This showed that high revenue doesn't equal high profit.

Additionally, 4 of the top 10 states by sales were losing money (Texas, Ohio,
Pennsylvania, Illinois). The Central region's poor performance was being masked
by its high sales volume.

These findings demonstrate why looking beyond top-line revenue is critical."""
    },
    {
        "question": "How did you handle data cleaning?",
        "answer": """I followed a systematic approach:

1. Converted Order Date and Ship Date from strings to datetime format for time-series analysis
2. Engineered 8 new features: Order Year, Month, Quarter, Weekday, Day, Month Name,
   Shipping Days, and Profit Margin percentage
3. Converted Postal Code from integer to string to preserve data integrity
4. Dropped Row ID (sequential index with no analytical value) and Country
   (only one unique value — United States)
5. Validated that no data was lost — 0 missing values, 0 rows dropped

The key insight from cleaning: Profit Margins range from -275% to +50%,
indicating extreme variability in product-level profitability."""
    },
    {
        "question": "Why did you choose SQL alongside Python?",
        "answer": """In a real company, data lives in databases — not CSV files. Demonstrating SQL
proficiency shows I can work with production data systems.

I used SQLite via SQLAlchemy to load the DataFrame into an in-memory database
and wrote 10 queries using GROUP BY, HAVING, CASE WHEN, COUNT(DISTINCT),
and calculated fields.

For example, my discount impact query used CASE WHEN to create discount brackets
and revealed that the profitability tipping point is exactly 20%.

Using both Python and SQL shows versatility — I can work with whatever tool
the team prefers."""
    },
    {
        "question": "How would you present these findings to a non-technical stakeholder?",
        "answer": """I would focus on three key stories with supporting charts:

1. THE DISCOUNT PROBLEM: 'We're losing $135K/year because of excessive discounts.
   Any discount above 20% costs us money. I recommend capping discounts at 20%.'
   [Show the Discount Impact chart]

2. THE PRODUCT PROBLEM: '304 of our products lose money. Tables alone cost us $17K.
   We should audit these products and either reprice or discontinue them.'
   [Show the Sub-Category Profit chart with red/green bars]

3. THE GROWTH OPPORTUNITY: 'Despite these problems, we've grown 51% in 4 years.
   Technology products and the West region are our profit engines — we should invest more there.'
   [Show the Yearly Growth chart]

I'd avoid technical jargon and let the visualizations tell the story."""
    },
    {
        "question": "What Python libraries did you use and why?",
        "answer": """- Pandas: Core library for data manipulation — used for groupby, aggregation,
  merge, filtering, and feature engineering. It's the industry standard for tabular data.

- NumPy: Used for numerical operations like np.where() for conditional column
  creation (handling division by zero in Profit Margin calculation).

- Matplotlib: Primary visualization library. Gave me full control over chart
  aesthetics — custom colors, dual axes, annotations, formatting.

- Seaborn: Used for color palettes and style settings. Built on top of matplotlib
  but with better statistical visualization defaults.

- SQLAlchemy: Created an in-memory SQLite database to run SQL queries on DataFrames.
  This is the same ORM used in production Flask/Django applications."""
    },
    {
        "question": "What would you do differently with more time?",
        "answer": """With more time, I would:

1. Add customer segmentation using RFM analysis (Recency, Frequency, Monetary)
   to classify customers into tiers

2. Build a cohort analysis to track customer retention over time

3. Create an interactive dashboard using Plotly or Streamlit for real-time filtering

4. Add statistical significance testing to validate whether regional differences
   are statistically meaningful or just noise

5. Perform market basket analysis to identify which products are frequently
   bought together (cross-selling opportunities)

6. Build a simple forecasting model using time-series techniques to predict
   next quarter's sales"""
    },
    {
        "question": "How did you ensure your analysis was accurate?",
        "answer": """I followed several validation practices:

1. Data Validation: Checked for missing values (0 found), duplicates (0 found),
   and verified data types after every transformation

2. Sanity Checks: Verified that total Sales and Profit matched before and after
   cleaning — no data was lost or corrupted

3. Cross-Validation: Ran the same business questions through both Python (Pandas)
   AND SQL independently — results matched exactly

4. Outlier Awareness: Identified extreme values (Profit Margin from -275% to 50%)
   but didn't remove them because they represent real business problems

5. Source Verification: All 18 insights are traceable back to specific analysis
   outputs — nothing was assumed or fabricated"""
    },
    {
        "question": "Explain the groupby operation you used most.",
        "answer": """The most important groupby was the category analysis:

df.groupby('Category').agg(
    Total_Sales=('Sales', 'sum'),
    Total_Profit=('Profit', 'sum'),
    Avg_Margin=('Profit Margin (%)', 'mean')
).sort_values('Total_Sales', ascending=False)

This groups all 9,994 rows by their Category (Technology, Furniture, Office Supplies),
then calculates sum of Sales, sum of Profit, and average Profit Margin for each group.

The .agg() method is powerful because it lets you apply DIFFERENT functions to
DIFFERENT columns in a single operation — similar to SQL's SELECT with GROUP BY.

This revealed that Technology has 15.6% margin while Furniture has only 3.9%."""
    },
    {
        "question": "What is the business impact of your recommendations?",
        "answer": """My top 3 recommendations have quantifiable impact:

1. CAP DISCOUNTS AT 20%: Could recover $135K+ annually. Data shows orders with
   >20% discount have negative margins. This is the single highest-impact change.

2. ADDRESS STATE-LEVEL LOSSES: Texas, Ohio, PA, and Illinois lose a combined $70K+.
   A regional profitability audit could identify the root cause.

3. AUDIT LOSS-MAKING PRODUCTS: 304 products lose $77K combined. Discontinuing or
   repricing even half of these would save ~$38K.

Total potential recovery: $200K+ annually — that's a 70% increase in current
profit ($286K). These are conservative estimates based on actual data."""
    },
]


def print_resume_content():
    """Print resume-ready content."""
    print("\n" + "=" * 70)
    print("         RESUME CONTENT")
    print("=" * 70)
    print(f"\n   Project Title: {RESUME_PROJECT_TITLE}")
    print(f"\n   Summary:\n   {RESUME_SUMMARY}")
    print("\n   Bullet Points (pick 3-4 for your resume):")
    for i, bullet in enumerate(RESUME_BULLET_POINTS, 1):
        print(f"   {i}. {bullet}")


def print_interview_prep():
    """Print interview Q&A."""
    print("\n" + "=" * 70)
    print("         INTERVIEW PREPARATION")
    print("=" * 70)
    for i, qa in enumerate(INTERVIEW_QA, 1):
        print(f"\n   Q{i}: {qa['question']}")
        print(f"\n   A: {qa['answer']}")
        print("   " + "-" * 60)


if __name__ == "__main__":
    print_resume_content()
    print_interview_prep()
