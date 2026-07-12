# 📊 Retail Sales Analytics & Business Insights

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3178C6?style=for-the-badge&logo=pandas&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-3776AB?style=for-the-badge&logo=python&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)

> **Driving Business Strategy Using Python, SQL, and Pandas**

A comprehensive, end-to-end data analytics project that analyzes the **Superstore Sales Dataset** (9,994 orders across 4 years) to uncover actionable business insights, identify loss-making products, evaluate regional performance, and provide data-driven recommendations for a retail business.

---

## 📑 Table of Contents
1. [Project Preview](#-project-preview)
2. [Project Objective](#-project-objective)
3. [Skills Demonstrated](#-skills-demonstrated)
4. [Tech Stack](#-tech-stack)
5. [Key Findings](#-key-findings)
6. [SQL Queries](#-sql-queries)
7. [Business Recommendations](#-business-recommendations)
8. [Challenges Faced](#-challenges-faced)
9. [Future Improvements](#-future-improvements)
10. [Project Structure](#-project-structure)
11. [How to Run](#-how-to-run)
12. [Dataset](#-dataset)
13. [Author](#-author)
14. [License](#-license)

---

## 📈 Project Preview

Here is a quick glance at some of the critical insights uncovered during this analysis:

### 1. Discount Impact on Profitability
*Discounts above 20% are destroying profitability. Orders with >50% discount have resulted in a $76K loss.*
![Discount Impact](outputs/charts/07_discount_impact.png)

### 2. Monthly Sales & Profit Trend
*Sales follow a distinct seasonal pattern, peaking heavily in Q4 (specifically November).*
![Monthly Sales Trend](outputs/charts/01_monthly_sales_trend.png)

### 3. Profit by Sub-Category
*Tables, Bookcases, and Supplies are consistently loss-making sub-categories requiring urgent pricing review.*
![Profit by Sub-Category](outputs/charts/03_profit_by_subcategory.png)

### 4. Regional Sales & Profit
*The West region dominates both sales and profit, while the Central region underperforms significantly in profit margin.*
![Regional Performance](outputs/charts/04_regional_performance.png)

---

## 🎯 Project Objective

Analyze 4 years of retail sales data to:
- Identify top-performing and underperforming products & categories.
- Discover seasonal sales trends and year-over-year growth.
- Evaluate regional and segment-wise performance.
- Analyze the impact of discounts on profitability.
- Generate actionable business recommendations backed by data.
- Demonstrate Python, SQL, and data visualization proficiency in a professional workflow.

---

## 💡 Skills Demonstrated

- **Data Cleaning & Preprocessing:** Handled datetime parsing, feature engineering (Shipping Days, Profit Margin), and validated data integrity.
- **Exploratory Data Analysis (EDA):** Discovered trends, anomalies, and correlations across 10 distinct business axes using Pandas.
- **SQL Analysis:** Designed and executed 10 complex queries (GROUP BY, HAVING, CASE WHEN) using an in-memory SQLite database.
- **Data Visualization:** Created 8 publication-quality, color-coded, and annotated charts using Matplotlib and Seaborn.
- **Business Intelligence & Storytelling:** Translated raw data into quantifiable insights and high-priority recommendations.
- **Customer Segmentation:** Analyzed consumer behavior across segments and identified the most and least profitable customer groups.

---

## 🛠 Tech Stack

| Tool | Purpose |
|------|---------|
| **Python 3.11** | Core programming language |
| **Pandas** | Data manipulation & aggregation |
| **NumPy** | Numerical operations & conditional logic |
| **Matplotlib & Seaborn** | Professional data visualization |
| **SQL (SQLite)** | Relational querying and business logic |
| **SQLAlchemy** | SQL engine for Pandas integration |

---

## 🔍 Key Findings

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

1. **Discount Abuse**: Discounts above 20% destroy profitability. Orders with 51%+ discount cost the company **$76,559 in losses**.
2. **Loss-Making Products**: 304 products (16% of the catalog) are unprofitable, costing **$77,092 combined**.
3. **State-Level Losses**: Texas (-$25,729), Ohio (-$16,971), Pennsylvania (-$15,560), and Illinois (-$12,608) lose money despite high sales volume.
4. **Category Margins**: Furniture has a dangerously low **3.9% margin**, compared to Technology's strong **15.6%**.

---

## 🗄️ SQL Queries

The project incorporates an embedded SQLite database to execute 10 business-critical queries:

| # | Query Goal | SQL Concepts Highlighted |
|---|------------|--------------------------|
| 1 | Revenue & Profit by Category | `GROUP BY`, `SUM`, `ROUND`, `ORDER BY` |
| 2 | Top 10 Sub-Categories | `LIMIT`, Multiple aggregations |
| 3 | Loss-Making Sub-Categories | `HAVING` clause |
| 4 | Regional Performance | `COUNT(DISTINCT)`, Calculated fields |
| 5 | Monthly Sales Trend | Multi-column `GROUP BY`, Date grouping |
| 6 | Year-over-Year Performance | Advanced aggregations |
| 7 | Top 10 Customers by Revenue | `ORDER BY DESC`, `LIMIT` |
| 8 | Discount Impact Analysis | `CASE WHEN` conditional bucketing |
| 9 | Ship Mode Performance | `AVG`, Margin calculations |
| 10| Top 10 States | Multi-metric profitability analysis |

---

## 🚀 Business Recommendations

| Priority | Recommendation | Expected Business Impact |
|----------|---------------|--------------------------|
| 🔴 **CRITICAL** | Cap maximum discount at 20% | Recover **$135K+** in annual losses |
| 🔴 **CRITICAL** | Audit & reprice the Tables sub-category | Eliminate **$17K** annual loss |
| 🟠 **HIGH** | Investigate profitability in TX, OH, PA, IL | Recover **$70K+** in state-level losses |
| 🟠 **HIGH** | Increase marketing spend in Technology | Improve overall corporate profit margin |
| 🟠 **HIGH** | Implement proactive Q4 inventory planning | Capture 10-15% more peak-season revenue |
| 🟡 **MEDIUM** | Build a Customer Profitability Dashboard | Shift sales team focus from pure revenue to profit |
| 🟡 **MEDIUM** | Expand operations in the West region | Grow regional profit by 15-20% (proven market) |
| 🟡 **MEDIUM** | Discontinue the bottom 16% of products | Recover **$77K** in bleeding product lines |

---

## 🧗 Challenges Faced

1. **Integrating SQL within a Python Pipeline**: Instead of running a standalone database, I utilized SQLAlchemy and an in-memory SQLite instance to query the Pandas DataFrame natively. This required careful type casting and robust data cleaning beforehand.
2. **Visualizing Complex Relationships**: Creating the dual-axis "Discount Impact" chart required synchronizing a bar chart (Total Profit) with a line chart (Profit Margin %) while using dynamic color-coding (red/green) for negative/positive values.
3. **Data Granularity**: Moving from transaction-level data (Order Lines) to Order-level and Customer-level metrics required precise `groupby` and `COUNT(DISTINCT)` logic to avoid double-counting revenue.

---

## 🔮 Future Improvements

If I were to expand this project further, I would consider:
- 📊 **Power BI / Tableau Dashboard**: Connecting the cleaned CSV to a BI tool for an interactive, drill-down dashboard experience.
- 🌐 **Streamlit Web App**: Building a lightweight web interface allowing users to filter sales data by date, region, and category dynamically.
- 🤖 **Machine Learning Sales Forecasting**: Using ARIMA or Prophet to predict next quarter's revenue based on historical trends.
- 👥 **Customer Lifetime Value (CLV)**: Implementing an RFM (Recency, Frequency, Monetary) model to segment customers into actionable marketing tiers.
- 📜 **Automated Report Generation**: Setting up a cron job to generate a weekly PDF snapshot of the business's health.

---

## 📂 Project Structure

```text
retail-sales-analytics/
|
|-- data/                          # Dataset files
|   |-- Sample - Superstore.csv    # Raw dataset (9,994 records)
|   +-- superstore_cleaned.csv     # Cleaned & enriched dataset
|
|-- src/                           # Modular source code
|   |-- analysis.py                # Main pipeline coordinator
|   |-- sql_queries.py             # 10 SQL business queries
|   |-- visualizations.py          # Chart generation logic
|   |-- insights.py                # 18 insights & recommendations
|   +-- resume_interview.py        # Portfolio Q&A notes
|
|-- outputs/
|   |-- charts/                    # 8 publication-quality PNG charts
|   +-- reports/                   # Business insight artifacts
|
|-- .gitignore                     # Ignored files
|-- requirements.txt               # Dependencies
|-- LICENSE                        # MIT License
+-- README.md                      # Project documentation
```

---

## 💻 How to Run

### 1. Clone the Repository
```bash
git clone https://github.com/meghasara2/Retail-Sales-Analytics.git
cd Retail-Sales-Analytics
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Full Analysis Pipeline
```bash
python src/analysis.py
```
*(This command will sequentially execute data cleaning, EDA, SQL queries, and generate all visualizations in the `outputs/` folder).*

---

## 📦 Dataset

- **Name**: Superstore Sales Dataset
- **Source**: [Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)
- **Records**: 9,994 orders
- **Time Period**: January 2014 - December 2017
- **Features**: 21 columns encompassing Sales, Profit, Discount, Category, Region, Segment, etc.

---

## 👤 Author

**Megha Sara Baiju**  
*Final Year Electronics & Communication Engineering (Data Science) Student passionate about Data Analytics, SQL, Python, Business Intelligence, and solving real-world business problems through data.*

---

## 📄 License

This project is licensed under the [MIT License](LICENSE) - see the LICENSE file for details.
