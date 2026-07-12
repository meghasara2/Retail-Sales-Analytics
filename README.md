# Retail Sales Analytics & Business Insights

> **Using Python, SQL and Pandas**

A comprehensive data analytics project that analyzes the **Superstore Sales Dataset** (9,994 orders across 4 years) to uncover actionable business insights, identify loss-making products, evaluate regional performance, and provide data-driven recommendations for a retail business.

---

## Project Objective

Analyze 4 years of retail sales data to:
- Identify top-performing and underperforming products & categories
- Discover seasonal sales trends and year-over-year growth
- Evaluate regional and segment-wise performance
- Analyze the impact of discounts on profitability
- Generate actionable business recommendations backed by data
- Demonstrate Python, SQL, and data visualization proficiency

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| **Python 3.11** | Core programming language |
| **Pandas** | Data manipulation & analysis |
| **NumPy** | Numerical computations |
| **Matplotlib** | Data visualization |
| **Seaborn** | Statistical visualizations |
| **SQL (SQLite)** | Business query analysis |
| **SQLAlchemy** | SQL engine for Python |

---

## Project Structure

```
retail-sales-analytics/
|
|-- data/                          # Dataset files
|   |-- Sample - Superstore.csv   # Raw dataset (9,994 records)
|   +-- superstore_cleaned.csv    # Cleaned & enriched dataset
|
|-- src/                           # Source code (modular design)
|   |-- analysis.py                # Main pipeline (Modules 2-4)
|   |-- sql_queries.py             # 10 SQL business queries
|   |-- visualizations.py          # 8 chart generation functions
|   +-- insights.py                # 18 insights + 10 recommendations
|
|-- outputs/
|   |-- charts/                    # 8 professional PNG charts (300 DPI)
|   +-- reports/                   # Business insight reports
|
|-- .gitignore
|-- requirements.txt
+-- README.md
```

---

## Key Findings

### Sales Overview (2014-2017)

| Metric | Value |
|--------|-------|
| Total Revenue | **$2,297,201** |
| Total Profit | **$286,397** |
| Overall Profit Margin | **12.5%** |
| Total Orders | 5,009 |
| Unique Customers | 793 |
| YoY Sales Growth | **51.4%** |

### Critical Business Problems Identified

1. **Discount Abuse**: Discounts above 20% destroy profitability. Orders with 51%+ discount cost the company $76,559 in losses.
2. **Loss-Making Products**: 304 products (16%) are unprofitable, costing $77,092 combined.
3. **State-Level Losses**: Texas (-$25,729), Ohio (-$16,971), Pennsylvania (-$15,560), Illinois (-$12,608) lose money despite high sales volume.
4. **Furniture Underperformance**: Furniture has only 3.9% margin vs Technology's 15.6%.

---

## Visualizations

### Monthly Sales & Profit Trend
![Monthly Sales Trend](outputs/charts/01_monthly_sales_trend.png)

### Profit by Sub-Category
![Profit by Sub-Category](outputs/charts/03_profit_by_subcategory.png)

### Regional Sales & Profit
![Regional Performance](outputs/charts/04_regional_performance.png)

### Discount Impact on Profitability
![Discount Impact](outputs/charts/07_discount_impact.png)

### Yearly Sales Growth
![Yearly Growth](outputs/charts/08_yearly_growth.png)

### Customer Segment Analysis
![Segment Analysis](outputs/charts/06_segment_analysis.png)

### Top 10 Products by Profit
![Top Products](outputs/charts/05_top_products_by_profit.png)

### Sales by Category
![Sales by Category](outputs/charts/02_sales_by_category.png)

---

## SQL Queries

10 business queries demonstrating SQL proficiency:

| # | Query | SQL Concepts Used |
|---|-------|-------------------|
| 1 | Revenue & Profit by Category | GROUP BY, SUM, ROUND, ORDER BY |
| 2 | Top 10 Sub-Categories | GROUP BY, LIMIT, multiple aggregations |
| 3 | Loss-Making Sub-Categories | HAVING clause |
| 4 | Regional Performance | COUNT(DISTINCT), calculated fields |
| 5 | Monthly Sales Trend | Multi-column GROUP BY |
| 6 | Year-over-Year Performance | Aggregate functions |
| 7 | Top 10 Customers | GROUP BY, ORDER BY DESC, LIMIT |
| 8 | Discount Impact Analysis | CASE WHEN, conditional grouping |
| 9 | Ship Mode Performance | AVG, calculated margins |
| 10 | Top 10 States | Multi-metric analysis |

---

## Business Recommendations

| Priority | Recommendation | Expected Impact |
|----------|---------------|-----------------|
| CRITICAL | Cap maximum discount at 20% | Recover $135K+ in losses |
| CRITICAL | Review Tables sub-category pricing | Eliminate $17K annual loss |
| HIGH | Fix profitability in TX, OH, PA, IL | Recover $70K+ in losses |
| HIGH | Increase investment in Technology | Improve overall margin |
| HIGH | Implement seasonal Q4 planning | Capture 10-15% more revenue |
| MEDIUM | Build customer profitability dashboard | Shift focus to profit |
| MEDIUM | Expand West region operations | Grow regional profit 15-20% |
| MEDIUM | Audit 304 loss-making products | Recover $77K in losses |

---

## How to Run

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/retail-sales-analytics.git
cd retail-sales-analytics
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Full Analysis Pipeline
```bash
cd src
python analysis.py
```

This runs all 7 modules sequentially:
- Module 2: Data Loading & Inspection
- Module 3: Data Cleaning & Preprocessing
- Module 4: Exploratory Data Analysis (10 analyses)
- Module 5: SQL Business Analysis (10 queries)
- Module 6: Visualization Generation (8 charts)
- Module 7: Business Insights & Recommendations

---

## Dataset

- **Name**: Superstore Sales Dataset
- **Source**: [Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)
- **Records**: 9,994 orders
- **Time Period**: January 2014 - December 2017
- **Features**: 21 columns (Sales, Profit, Discount, Category, Region, Segment, etc.)

---

## Author

**Megha**
- Final Year Engineering Student
- Aspiring Data Analyst / Associate Data Scientist

---

## License

This project is for educational and portfolio purposes.
