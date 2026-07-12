# ===================================================================
# Visualization Module
# ===================================================================
#
# This module creates professional, publication-quality charts
# for the Retail Sales Analytics project.
#
# Charts Generated:
#   1. Monthly Sales Trend (line chart)
#   2. Sales by Category (bar chart)
#   3. Profit by Sub-Category (horizontal bar)
#   4. Regional Sales & Profit (grouped bar)
#   5. Top 10 Products by Profit (horizontal bar)
#   6. Customer Segment Analysis (donut + bar)
#   7. Discount Impact on Profit (bar chart)
#   8. Yearly Sales Growth (bar + line combo)
#
# Style Guide:
#   - Dark professional theme for modern look
#   - Consistent color palette across all charts
#   - Clear titles, labels, and annotations
#   - High resolution (300 DPI) for portfolio/README use
# ===================================================================

import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import seaborn as sns
import numpy as np
import pandas as pd
import os
import sys

# Fix Unicode output on Windows terminals
sys.stdout.reconfigure(encoding='utf-8')

# ===================================================================
# GLOBAL STYLE CONFIGURATION
# ===================================================================
# Setting up a consistent, professional look for ALL charts.
# This is called once and applies to every chart we create.
# ===================================================================

def setup_chart_style():
    """
    Configure the global matplotlib style for professional charts.

    We use a dark background with custom colors to create
    modern, visually striking charts suitable for portfolios.
    """
    # Use seaborn's whitegrid style as base
    sns.set_style("whitegrid")

    # Custom color palette -- professional and colorblind-friendly
    # These colors are carefully chosen for visual distinction
    COLORS = {
        'primary': '#2196F3',      # Blue
        'secondary': '#FF9800',    # Orange
        'success': '#4CAF50',      # Green
        'danger': '#F44336',       # Red
        'purple': '#9C27B0',       # Purple
        'teal': '#009688',         # Teal
        'pink': '#E91E63',         # Pink
        'amber': '#FFC107',        # Amber
    }

    # Color palette as a list (for sequential use in charts)
    PALETTE = ['#2196F3', '#FF9800', '#4CAF50', '#F44336',
               '#9C27B0', '#009688', '#E91E63', '#FFC107']

    # Global matplotlib settings
    plt.rcParams.update({
        'figure.figsize': (12, 7),          # Default chart size
        'figure.dpi': 100,                   # Display resolution
        'savefig.dpi': 300,                  # Save resolution (high quality)
        'font.size': 11,                     # Base font size
        'axes.titlesize': 16,                # Title font size
        'axes.labelsize': 12,                # Axis label font size
        'axes.titleweight': 'bold',          # Bold titles
        'figure.facecolor': 'white',         # White background
        'axes.facecolor': '#FAFAFA',         # Slight gray for plot area
        'grid.alpha': 0.3,                   # Subtle gridlines
        'axes.spines.top': False,            # Remove top border
        'axes.spines.right': False,          # Remove right border
    })

    return COLORS, PALETTE


# ===================================================================
# CHART GENERATION FUNCTIONS
# ===================================================================

def create_monthly_sales_trend(df, save_path):
    """
    Chart 1: Monthly Sales Trend (Line Chart)

    Shows how sales evolve over time, revealing seasonal patterns
    and growth trends across all 4 years.
    """
    print("   Creating Chart 1: Monthly Sales Trend...")

    # Create a 'Year-Month' column for time series plotting
    monthly = df.groupby(['Order Year', 'Order Month']).agg(
        Sales=('Sales', 'sum'),
        Profit=('Profit', 'sum')
    ).reset_index()

    # Create a proper date column for x-axis
    monthly['Date'] = pd.to_datetime(
        monthly['Order Year'].astype(str) + '-' +
        monthly['Order Month'].astype(str) + '-01'
    )

    fig, ax = plt.subplots(figsize=(14, 7))

    # Plot Sales line
    ax.plot(monthly['Date'], monthly['Sales'],
            color='#2196F3', linewidth=2.5, marker='o',
            markersize=4, label='Sales', zorder=5)

    # Plot Profit line
    ax.plot(monthly['Date'], monthly['Profit'],
            color='#4CAF50', linewidth=2.5, marker='s',
            markersize=4, label='Profit', zorder=5)

    # Fill area under sales line for visual impact
    ax.fill_between(monthly['Date'], monthly['Sales'],
                    alpha=0.1, color='#2196F3')

    # Add a zero line for profit reference
    ax.axhline(y=0, color='gray', linestyle='--', alpha=0.5)

    ax.set_title('Monthly Sales & Profit Trend (2014-2017)', fontsize=18, pad=20)
    ax.set_xlabel('Date', fontsize=13)
    ax.set_ylabel('Amount ($)', fontsize=13)
    ax.legend(fontsize=12, loc='upper left')

    # Format y-axis with dollar signs
    ax.yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, p: f'${x:,.0f}'))

    plt.tight_layout()
    plt.savefig(save_path, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"   [OK] Saved: {save_path}")


def create_sales_by_category(df, save_path):
    """
    Chart 2: Sales by Category (Bar Chart)

    Compares total sales across the 3 product categories
    with profit overlay for context.
    """
    print("   Creating Chart 2: Sales by Category...")

    cat_data = df.groupby('Category').agg(
        Sales=('Sales', 'sum'),
        Profit=('Profit', 'sum')
    ).sort_values('Sales', ascending=True)

    fig, ax = plt.subplots(figsize=(10, 6))

    # Horizontal bar chart (easier to read category names)
    bars_sales = ax.barh(cat_data.index, cat_data['Sales'],
                         color=['#2196F3', '#FF9800', '#4CAF50'],
                         height=0.5, label='Sales', edgecolor='white')

    # Add value labels on bars
    for bar, val in zip(bars_sales, cat_data['Sales']):
        ax.text(val - val * 0.02, bar.get_y() + bar.get_height() / 2,
                f'${val:,.0f}', ha='right', va='center',
                fontsize=12, fontweight='bold', color='white')

    ax.set_title('Total Sales by Category', fontsize=18, pad=20)
    ax.set_xlabel('Sales ($)', fontsize=13)
    ax.xaxis.set_major_formatter(ticker.FuncFormatter(lambda x, p: f'${x:,.0f}'))

    plt.tight_layout()
    plt.savefig(save_path, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"   [OK] Saved: {save_path}")


def create_profit_by_subcategory(df, save_path):
    """
    Chart 3: Profit by Sub-Category (Horizontal Bar)

    Shows profitability of each sub-category, highlighting
    loss-making ones in red -- a critical business insight.
    """
    print("   Creating Chart 3: Profit by Sub-Category...")

    subcat = df.groupby('Sub-Category')['Profit'].sum().sort_values()

    fig, ax = plt.subplots(figsize=(12, 8))

    # Color bars: red for negative profit, green for positive
    colors = ['#F44336' if v < 0 else '#4CAF50' for v in subcat.values]

    bars = ax.barh(subcat.index, subcat.values, color=colors,
                   height=0.6, edgecolor='white')

    # Add value labels
    for bar, val in zip(bars, subcat.values):
        x_pos = val + 500 if val >= 0 else val - 500
        ha = 'left' if val >= 0 else 'right'
        ax.text(x_pos, bar.get_y() + bar.get_height() / 2,
                f'${val:,.0f}', ha=ha, va='center', fontsize=10)

    # Add a vertical line at zero
    ax.axvline(x=0, color='black', linewidth=0.8)

    ax.set_title('Profit by Sub-Category', fontsize=18, pad=20)
    ax.set_xlabel('Profit ($)', fontsize=13)
    ax.xaxis.set_major_formatter(ticker.FuncFormatter(lambda x, p: f'${x:,.0f}'))

    plt.tight_layout()
    plt.savefig(save_path, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"   [OK] Saved: {save_path}")


def create_regional_performance(df, save_path):
    """
    Chart 4: Regional Sales & Profit (Grouped Bar Chart)

    Compares all 4 regions side-by-side on both sales and profit.
    """
    print("   Creating Chart 4: Regional Performance...")

    region = df.groupby('Region').agg(
        Sales=('Sales', 'sum'),
        Profit=('Profit', 'sum')
    ).sort_values('Sales', ascending=False)

    fig, ax = plt.subplots(figsize=(10, 6))

    x = np.arange(len(region.index))
    width = 0.35

    bars1 = ax.bar(x - width/2, region['Sales'], width,
                   label='Sales', color='#2196F3', edgecolor='white')
    bars2 = ax.bar(x + width/2, region['Profit'], width,
                   label='Profit', color='#4CAF50', edgecolor='white')

    # Add value labels on top of bars
    for bar in bars1:
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 5000,
                f'${bar.get_height():,.0f}', ha='center', va='bottom',
                fontsize=9, fontweight='bold')
    for bar in bars2:
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 5000,
                f'${bar.get_height():,.0f}', ha='center', va='bottom',
                fontsize=9, fontweight='bold')

    ax.set_title('Sales & Profit by Region', fontsize=18, pad=20)
    ax.set_xlabel('Region', fontsize=13)
    ax.set_ylabel('Amount ($)', fontsize=13)
    ax.set_xticks(x)
    ax.set_xticklabels(region.index, fontsize=12)
    ax.legend(fontsize=12)
    ax.yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, p: f'${x:,.0f}'))

    plt.tight_layout()
    plt.savefig(save_path, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"   [OK] Saved: {save_path}")


def create_top_products(df, save_path):
    """
    Chart 5: Top 10 Products by Profit (Horizontal Bar)

    Highlights the most profitable products in the catalog.
    """
    print("   Creating Chart 5: Top 10 Products by Profit...")

    product = df.groupby('Product Name')['Profit'].sum().nlargest(10).sort_values()

    fig, ax = plt.subplots(figsize=(12, 7))

    # Truncate long product names for readability
    labels = [name[:40] + '...' if len(name) > 40 else name
              for name in product.index]

    colors = sns.color_palette('viridis', n_colors=10)

    bars = ax.barh(labels, product.values, color=colors,
                   height=0.6, edgecolor='white')

    # Add value labels
    for bar, val in zip(bars, product.values):
        ax.text(val + 200, bar.get_y() + bar.get_height() / 2,
                f'${val:,.0f}', ha='left', va='center', fontsize=10)

    ax.set_title('Top 10 Products by Profit', fontsize=18, pad=20)
    ax.set_xlabel('Total Profit ($)', fontsize=13)
    ax.xaxis.set_major_formatter(ticker.FuncFormatter(lambda x, p: f'${x:,.0f}'))

    plt.tight_layout()
    plt.savefig(save_path, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"   [OK] Saved: {save_path}")


def create_segment_analysis(df, save_path):
    """
    Chart 6: Customer Segment Analysis (Pie + Bar Combo)

    Shows the distribution of sales across customer segments
    and their relative profitability.
    """
    print("   Creating Chart 6: Customer Segment Analysis...")

    segment = df.groupby('Segment').agg(
        Sales=('Sales', 'sum'),
        Profit=('Profit', 'sum'),
        Orders=('Order ID', 'nunique')
    ).sort_values('Sales', ascending=False)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

    # Left: Donut chart for sales distribution
    colors_pie = ['#2196F3', '#FF9800', '#4CAF50']
    wedges, texts, autotexts = ax1.pie(
        segment['Sales'], labels=segment.index,
        autopct='%1.1f%%', colors=colors_pie, startangle=90,
        textprops={'fontsize': 12},
        wedgeprops={'edgecolor': 'white', 'linewidth': 2}
    )
    # Create donut effect
    centre_circle = plt.Circle((0, 0), 0.55, fc='white')
    ax1.add_artist(centre_circle)
    ax1.set_title('Sales Distribution by Segment', fontsize=14, pad=15)

    # Right: Bar chart for profit comparison
    bars = ax2.bar(segment.index, segment['Profit'],
                   color=colors_pie, edgecolor='white', width=0.5)
    for bar, val in zip(bars, segment['Profit']):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2000,
                f'${val:,.0f}', ha='center', va='bottom',
                fontsize=11, fontweight='bold')

    ax2.set_title('Profit by Segment', fontsize=14, pad=15)
    ax2.set_ylabel('Profit ($)', fontsize=12)
    ax2.yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, p: f'${x:,.0f}'))

    plt.suptitle('Customer Segment Analysis', fontsize=18, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig(save_path, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"   [OK] Saved: {save_path}")


def create_discount_impact(df, save_path):
    """
    Chart 7: Discount Impact on Profit (Bar Chart)

    Shows how increasing discounts destroy profitability.
    This is one of the most impactful business charts.
    """
    print("   Creating Chart 7: Discount Impact on Profit...")

    # Create discount bins
    df_temp = df.copy()
    df_temp['Discount Range'] = pd.cut(
        df_temp['Discount'],
        bins=[-0.01, 0, 0.1, 0.2, 0.3, 0.5, 1.0],
        labels=['0%', '1-10%', '11-20%', '21-30%', '31-50%', '51%+']
    )

    discount_profit = df_temp.groupby('Discount Range', observed=False).agg(
        Profit=('Profit', 'sum'),
        Margin=('Profit Margin (%)', 'mean')
    )

    fig, ax1 = plt.subplots(figsize=(11, 7))

    # Color: green for positive profit, red for negative
    colors = ['#4CAF50' if v >= 0 else '#F44336' for v in discount_profit['Profit']]

    bars = ax1.bar(discount_profit.index.astype(str), discount_profit['Profit'],
                   color=colors, edgecolor='white', width=0.6)

    # Add value labels
    for bar, val in zip(bars, discount_profit['Profit']):
        y_pos = bar.get_height() + 3000 if val >= 0 else bar.get_height() - 8000
        ax1.text(bar.get_x() + bar.get_width()/2, y_pos,
                f'${val:,.0f}', ha='center', va='bottom',
                fontsize=10, fontweight='bold')

    # Add profit margin line on secondary axis
    ax2 = ax1.twinx()
    ax2.plot(discount_profit.index.astype(str), discount_profit['Margin'],
             color='#FF9800', linewidth=3, marker='D', markersize=8,
             label='Avg Profit Margin (%)', zorder=10)
    ax2.axhline(y=0, color='gray', linestyle='--', alpha=0.5)
    ax2.set_ylabel('Avg Profit Margin (%)', fontsize=12, color='#FF9800')
    ax2.legend(loc='upper right', fontsize=11)

    ax1.set_title('Discount Impact on Profitability', fontsize=18, pad=20)
    ax1.set_xlabel('Discount Range', fontsize=13)
    ax1.set_ylabel('Total Profit ($)', fontsize=13)
    ax1.yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, p: f'${x:,.0f}'))

    plt.tight_layout()
    plt.savefig(save_path, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"   [OK] Saved: {save_path}")


def create_yearly_growth(df, save_path):
    """
    Chart 8: Yearly Sales Growth (Bar + Line Combo)

    Shows year-over-year sales with growth rate overlay,
    demonstrating the business trajectory.
    """
    print("   Creating Chart 8: Yearly Sales Growth...")

    yearly = df.groupby('Order Year').agg(
        Sales=('Sales', 'sum'),
        Profit=('Profit', 'sum')
    ).reset_index()

    # Calculate growth rate
    yearly['Growth %'] = yearly['Sales'].pct_change() * 100

    fig, ax1 = plt.subplots(figsize=(10, 6))

    # Bar chart for sales
    colors = ['#2196F3', '#42A5F5', '#64B5F6', '#90CAF9']
    bars = ax1.bar(yearly['Order Year'].astype(str), yearly['Sales'],
                   color=colors, edgecolor='white', width=0.5)

    # Add value labels on bars
    for bar, val in zip(bars, yearly['Sales']):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 10000,
                f'${val:,.0f}', ha='center', va='bottom',
                fontsize=11, fontweight='bold')

    # Growth rate line on secondary axis
    ax2 = ax1.twinx()
    growth_vals = yearly['Growth %'].fillna(0)
    ax2.plot(yearly['Order Year'].astype(str), growth_vals,
             color='#F44336', linewidth=3, marker='o', markersize=10,
             label='YoY Growth %', zorder=10)

    # Add growth labels
    for i, (year, growth) in enumerate(zip(yearly['Order Year'], growth_vals)):
        if growth != 0:
            ax2.annotate(f'{growth:.1f}%',
                        (str(year), growth),
                        textcoords="offset points",
                        xytext=(0, 15), ha='center',
                        fontsize=11, fontweight='bold', color='#F44336')

    ax1.set_title('Yearly Sales & Growth Rate', fontsize=18, pad=20)
    ax1.set_xlabel('Year', fontsize=13)
    ax1.set_ylabel('Total Sales ($)', fontsize=13)
    ax2.set_ylabel('Growth Rate (%)', fontsize=12, color='#F44336')
    ax2.legend(loc='upper left', fontsize=11)
    ax1.yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, p: f'${x:,.0f}'))

    plt.tight_layout()
    plt.savefig(save_path, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"   [OK] Saved: {save_path}")


# ===================================================================
# MAIN VISUALIZATION FUNCTION
# ===================================================================

def create_all_visualizations(df, output_dir='outputs/charts'):
    """
    Generate all 8 professional charts and save them.

    Parameters:
        df (pd.DataFrame): Cleaned dataset.
        output_dir (str): Directory to save chart images.
    """

    print("\n" + "=" * 70)
    print("         CREATING PROFESSIONAL VISUALIZATIONS")
    print("=" * 70)

    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)

    # Set up the global chart style
    COLORS, PALETTE = setup_chart_style()
    print(f"\n   Output directory: {output_dir}/")
    print("   Generating 8 charts...\n")

    # Generate all charts
    create_monthly_sales_trend(df, f'{output_dir}/01_monthly_sales_trend.png')
    create_sales_by_category(df, f'{output_dir}/02_sales_by_category.png')
    create_profit_by_subcategory(df, f'{output_dir}/03_profit_by_subcategory.png')
    create_regional_performance(df, f'{output_dir}/04_regional_performance.png')
    create_top_products(df, f'{output_dir}/05_top_products_by_profit.png')
    create_segment_analysis(df, f'{output_dir}/06_segment_analysis.png')
    create_discount_impact(df, f'{output_dir}/07_discount_impact.png')
    create_yearly_growth(df, f'{output_dir}/08_yearly_growth.png')

    print(f"\n   All 8 charts saved to: {output_dir}/")
    print("\n" + "=" * 70)
    print("   [DONE] MODULE 6 COMPLETE: All visualizations created!")
    print("=" * 70)


# ===================================================================
# Standalone Execution
# ===================================================================
if __name__ == "__main__":
    print("This module is designed to be imported by analysis.py")
    print("Run 'python src/analysis.py' to execute the full pipeline.")
