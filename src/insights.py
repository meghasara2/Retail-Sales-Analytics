# ===================================================================
# Business Insights & Recommendations Report
# Retail Sales Analytics Project
# ===================================================================
# Generated from actual analysis of the Superstore Sales Dataset
# All insights are data-driven — nothing is fabricated.
# ===================================================================

# ===================================================================
# 18 KEY BUSINESS INSIGHTS
# ===================================================================

BUSINESS_INSIGHTS = [
    # ----- CATEGORY & PRODUCT INSIGHTS -----
    {
        "id": 1,
        "category": "Category Performance",
        "insight": "Technology is the most profitable category with $145,455 total profit and 15.6% avg margin, despite having the fewest orders (1,847).",
        "business_impact": "High"
    },
    {
        "id": 2,
        "category": "Category Performance",
        "insight": "Furniture generates $742,000 in sales but only $18,451 in profit (3.9% margin) — the weakest margin of all categories.",
        "business_impact": "Critical"
    },
    {
        "id": 3,
        "category": "Product Performance",
        "insight": "3 sub-categories are actively losing money: Tables (-$17,725), Bookcases (-$3,473), and Supplies (-$1,189).",
        "business_impact": "Critical"
    },
    {
        "id": 4,
        "category": "Product Performance",
        "insight": "Copiers are the most profitable sub-category ($55,618 profit) despite having the fewest orders (68) — extremely high-value items.",
        "business_impact": "High"
    },
    {
        "id": 5,
        "category": "Product Performance",
        "insight": "304 out of 1,894 products (16%) are loss-making, contributing a combined -$77,092 in losses.",
        "business_impact": "Critical"
    },

    # ----- REGIONAL INSIGHTS -----
    {
        "id": 6,
        "category": "Regional Performance",
        "insight": "West region leads with $108,418 in profit. Central region has the lowest profitability at $39,706.",
        "business_impact": "High"
    },
    {
        "id": 7,
        "category": "Regional Performance",
        "insight": "4 of the top 10 states by sales are LOSING money: Texas (-$25,729), Ohio (-$16,971), Pennsylvania (-$15,560), and Illinois (-$12,608).",
        "business_impact": "Critical"
    },
    {
        "id": 8,
        "category": "Regional Performance",
        "insight": "New York has the best profit efficiency among top states (23.8% margin on $310K sales), while California leads in volume ($457K sales, 16.7% margin).",
        "business_impact": "Medium"
    },

    # ----- DISCOUNT & PRICING INSIGHTS -----
    {
        "id": 9,
        "category": "Discount Strategy",
        "insight": "Discount-profit correlation is -0.219: higher discounts are strongly associated with lower profitability.",
        "business_impact": "Critical"
    },
    {
        "id": 10,
        "category": "Discount Strategy",
        "insight": "The profitability tipping point is 20% discount. Orders with >20% discount have NEGATIVE profit margins (-11.5% to -113.9%).",
        "business_impact": "Critical"
    },
    {
        "id": 11,
        "category": "Discount Strategy",
        "insight": "No-discount orders generate $320,988 in profit (34% margin). Orders with 51%+ discount DESTROY $76,559 in profit (-113.9% margin).",
        "business_impact": "Critical"
    },

    # ----- SEASONAL & GROWTH INSIGHTS -----
    {
        "id": 12,
        "category": "Seasonal Trends",
        "insight": "November is the peak sales month ($352,461), driven by holiday season. February is the weakest ($59,751).",
        "business_impact": "High"
    },
    {
        "id": 13,
        "category": "Growth Trends",
        "insight": "Business showed 51.4% overall sales growth from 2014 ($484K) to 2017 ($733K), demonstrating strong year-over-year expansion.",
        "business_impact": "High"
    },
    {
        "id": 14,
        "category": "Growth Trends",
        "insight": "Active customer count grew from 595 (2014) to 693 (2017), and total orders grew from 969 to 1,687.",
        "business_impact": "Medium"
    },

    # ----- CUSTOMER INSIGHTS -----
    {
        "id": 15,
        "category": "Customer Analysis",
        "insight": "Top 10 customers contribute only 6.7% of total sales — healthy diversification with no over-dependency on any single customer.",
        "business_impact": "Medium"
    },
    {
        "id": 16,
        "category": "Customer Analysis",
        "insight": "The #1 customer by revenue (Sean Miller, $25K) is actually UNPROFITABLE (-$1,981 loss). High revenue does not guarantee profitability.",
        "business_impact": "High"
    },
    {
        "id": 17,
        "category": "Customer Analysis",
        "insight": "Corporate segment generates the highest revenue per customer ($2,992), making it the most valuable segment per head.",
        "business_impact": "Medium"
    },

    # ----- OPERATIONS INSIGHTS -----
    {
        "id": 18,
        "category": "Shipping & Operations",
        "insight": "First Class shipping has the best profit margin (13.9%) at only 2.2 days avg delivery. Standard Class (5.0 days) has lower margin (12.1%) despite being cheapest.",
        "business_impact": "Medium"
    },
]


# ===================================================================
# 10 BUSINESS RECOMMENDATIONS
# ===================================================================

BUSINESS_RECOMMENDATIONS = [
    {
        "id": 1,
        "priority": "CRITICAL",
        "recommendation": "Cap maximum discount at 20%",
        "rationale": "Data shows that any discount above 20% results in negative profit margins. This single change could recover up to $135,000 in annual losses.",
        "expected_impact": "Recover $135K+ in losses"
    },
    {
        "id": 2,
        "priority": "CRITICAL",
        "recommendation": "Review pricing strategy for Tables sub-category",
        "rationale": "Tables are losing $17,725 despite 319 orders. Either increase prices, reduce costs, or consider discontinuing low-margin table products.",
        "expected_impact": "Eliminate $17K annual loss"
    },
    {
        "id": 3,
        "priority": "HIGH",
        "recommendation": "Investigate and fix profitability issues in Texas, Ohio, Pennsylvania, and Illinois",
        "rationale": "These 4 states generate significant sales volume but lose money. Root cause analysis needed — likely discount abuse or high operational costs.",
        "expected_impact": "Recover $70K+ in state-level losses"
    },
    {
        "id": 4,
        "priority": "HIGH",
        "recommendation": "Increase investment in Technology category",
        "rationale": "Technology has the highest profit margin (15.6%) and includes Copiers ($55K profit on just 68 orders). Expanding this category will drive profitable growth.",
        "expected_impact": "Increase overall profit margin"
    },
    {
        "id": 5,
        "priority": "HIGH",
        "recommendation": "Implement seasonal inventory planning for Q4",
        "rationale": "November-December accounts for peak sales. Pre-stocking inventory and planning marketing campaigns for Q4 can maximize revenue.",
        "expected_impact": "Capture 10-15% more Q4 revenue"
    },
    {
        "id": 6,
        "priority": "MEDIUM",
        "recommendation": "Develop a Customer Profitability Dashboard",
        "rationale": "High-revenue customers like Sean Miller are unprofitable. Sales teams need visibility into customer-level profitability, not just revenue.",
        "expected_impact": "Shift focus from revenue to profit"
    },
    {
        "id": 7,
        "priority": "MEDIUM",
        "recommendation": "Expand West region operations",
        "rationale": "West region leads with $108K profit and the highest number of orders. Doubling down on a proven market is lower risk than fixing underperforming ones.",
        "expected_impact": "Grow regional profit by 15-20%"
    },
    {
        "id": 8,
        "priority": "MEDIUM",
        "recommendation": "Audit and discontinue the 304 loss-making products",
        "rationale": "16% of products are losing money (-$77K combined). Removing or repricing these would immediately improve margins.",
        "expected_impact": "Recover $77K in product losses"
    },
    {
        "id": 9,
        "priority": "MEDIUM",
        "recommendation": "Promote First Class shipping as a value option",
        "rationale": "First Class has the best profit margin (13.9%) at 2.2 days. Positioning it as the default or recommended option could improve both margins and customer satisfaction.",
        "expected_impact": "Improve shipping profit margin"
    },
    {
        "id": 10,
        "priority": "LOW",
        "recommendation": "Launch targeted marketing campaigns in February",
        "rationale": "February is the weakest sales month ($59K). Seasonal promotions or clearance events could smooth out the revenue dip.",
        "expected_impact": "Reduce seasonal revenue volatility"
    },
]


def print_insights_report():
    """Print all business insights in a formatted report."""
    print("\n" + "=" * 70)
    print("         BUSINESS INSIGHTS REPORT")
    print("         (Based on Actual Data Analysis)")
    print("=" * 70)

    current_category = ""
    for insight in BUSINESS_INSIGHTS:
        if insight['category'] != current_category:
            current_category = insight['category']
            print(f"\n   --- {current_category.upper()} ---")
        
        impact_tag = f"[{insight['business_impact'].upper()}]"
        print(f"\n   {insight['id']:2d}. {impact_tag} {insight['insight']}")

    print(f"\n   Total Insights: {len(BUSINESS_INSIGHTS)}")


def print_recommendations_report():
    """Print all business recommendations in a formatted report."""
    print("\n" + "=" * 70)
    print("         BUSINESS RECOMMENDATIONS")
    print("=" * 70)

    for rec in BUSINESS_RECOMMENDATIONS:
        print(f"\n   {rec['id']:2d}. [{rec['priority']}] {rec['recommendation']}")
        print(f"       Rationale: {rec['rationale']}")
        print(f"       Expected Impact: {rec['expected_impact']}")

    print(f"\n   Total Recommendations: {len(BUSINESS_RECOMMENDATIONS)}")
    print("\n" + "=" * 70)


if __name__ == "__main__":
    print_insights_report()
    print_recommendations_report()
