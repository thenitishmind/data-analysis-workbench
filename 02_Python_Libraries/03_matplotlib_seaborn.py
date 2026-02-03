"""
=============================================================================
📚 PYTHON LIBRARIES - LESSON 3: MATPLOTLIB & SEABORN
=============================================================================
Author: Data Analyst Learning Project
Purpose: Learn Data Visualization - Essential for presenting insights!

🎯 What you will learn:
   - Line plots, Bar charts, Pie charts
   - Scatter plots, Histograms, Box plots
   - Customizing plots
   - Seaborn for statistical visualization
   - Creating dashboards
   
⚠️ INSTALL FIRST: pip install matplotlib seaborn
=============================================================================
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import os

# Get the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Set style for better looking plots
plt.style.use('seaborn-v0_8-whitegrid')  # Clean professional style
sns.set_palette("husl")  # Nice color palette

# ============================================================================
# 🔹 SECTION 1: BASIC LINE PLOT
# ============================================================================
print("=" * 60)
print("🔹 SECTION 1: LINE PLOT")
print("=" * 60)

# Sample data - Monthly sales
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
sales_2023 = [45000, 52000, 48000, 61000, 55000, 67000, 72000, 69000, 75000, 82000, 88000, 95000]
sales_2024 = [50000, 58000, 55000, 68000, 62000, 75000, 80000, 77000, 85000, 92000, 98000, 110000]

# Create figure
plt.figure(figsize=(12, 6))
plt.plot(months, sales_2023, marker='o', linewidth=2, label='2023', color='#3498db')
plt.plot(months, sales_2024, marker='s', linewidth=2, label='2024', color='#e74c3c')

# Customize
plt.title('Monthly Sales Comparison (2023 vs 2024)', fontsize=16, fontweight='bold')
plt.xlabel('Month', fontsize=12)
plt.ylabel('Sales (₹)', fontsize=12)
plt.legend(loc='upper left', fontsize=10)
plt.grid(True, alpha=0.3)

# Add annotations
max_2024_idx = sales_2024.index(max(sales_2024))
plt.annotate(f'Peak: ₹{max(sales_2024):,}', 
             xy=(months[max_2024_idx], max(sales_2024)),
             xytext=(months[max_2024_idx-2], max(sales_2024)+5000),
             arrowprops=dict(arrowstyle='->', color='red'),
             fontsize=10, color='red')

# Save and show
line_plot_path = os.path.join(SCRIPT_DIR, 'charts', '01_line_plot.png')
os.makedirs(os.path.dirname(line_plot_path), exist_ok=True)
plt.savefig(line_plot_path, dpi=150, bbox_inches='tight')
plt.close()
print(f"✅ Saved: {line_plot_path}")


# ============================================================================
# 🔹 SECTION 2: BAR CHART
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 2: BAR CHART")
print("=" * 60)

# Product-wise sales
products = ['Laptop', 'Phone', 'Tablet', 'Watch', 'Earbuds']
sales = [450000, 680000, 320000, 280000, 150000]
colors = ['#3498db', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6']

# Vertical bar chart
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Bar chart 1: Vertical
bars = axes[0].bar(products, sales, color=colors, edgecolor='black', linewidth=1.2)
axes[0].set_title('Product-wise Sales (Vertical)', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Product')
axes[0].set_ylabel('Sales (₹)')

# Add value labels on bars
for bar, value in zip(bars, sales):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 10000,
                 f'₹{value:,}', ha='center', va='bottom', fontsize=9)

# Bar chart 2: Horizontal
axes[1].barh(products, sales, color=colors, edgecolor='black', linewidth=1.2)
axes[1].set_title('Product-wise Sales (Horizontal)', fontsize=14, fontweight='bold')
axes[1].set_xlabel('Sales (₹)')
axes[1].set_ylabel('Product')

# Add value labels
for i, value in enumerate(sales):
    axes[1].text(value + 10000, i, f'₹{value:,}', va='center', fontsize=9)

plt.tight_layout()
bar_chart_path = os.path.join(SCRIPT_DIR, 'charts', '02_bar_chart.png')
plt.savefig(bar_chart_path, dpi=150, bbox_inches='tight')
plt.close()
print(f"✅ Saved: {bar_chart_path}")


# Grouped bar chart
print("\n--- Grouped Bar Chart ---")
quarters = ['Q1', 'Q2', 'Q3', 'Q4']
product_a = [100000, 120000, 115000, 140000]
product_b = [80000, 95000, 105000, 120000]
product_c = [60000, 70000, 75000, 90000]

x = np.arange(len(quarters))
width = 0.25

fig, ax = plt.subplots(figsize=(10, 6))
bars1 = ax.bar(x - width, product_a, width, label='Product A', color='#3498db')
bars2 = ax.bar(x, product_b, width, label='Product B', color='#e74c3c')
bars3 = ax.bar(x + width, product_c, width, label='Product C', color='#2ecc71')

ax.set_title('Quarterly Sales by Product', fontsize=14, fontweight='bold')
ax.set_xlabel('Quarter')
ax.set_ylabel('Sales (₹)')
ax.set_xticks(x)
ax.set_xticklabels(quarters)
ax.legend()
ax.grid(axis='y', alpha=0.3)

grouped_bar_path = os.path.join(SCRIPT_DIR, 'charts', '03_grouped_bar.png')
plt.savefig(grouped_bar_path, dpi=150, bbox_inches='tight')
plt.close()
print(f"✅ Saved: {grouped_bar_path}")


# ============================================================================
# 🔹 SECTION 3: PIE CHART
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 3: PIE CHART")
print("=" * 60)

# Market share data
categories = ['Electronics', 'Clothing', 'Food', 'Furniture', 'Others']
market_share = [35, 25, 20, 12, 8]
explode = (0.05, 0, 0, 0, 0)  # Explode the first slice

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Pie chart 1: Basic
axes[0].pie(market_share, labels=categories, autopct='%1.1f%%', 
            colors=sns.color_palette("husl", len(categories)),
            explode=explode, startangle=90, shadow=True)
axes[0].set_title('Market Share Distribution', fontsize=14, fontweight='bold')

# Pie chart 2: Donut chart
wedges, texts, autotexts = axes[1].pie(market_share, labels=categories, autopct='%1.1f%%',
                                        colors=sns.color_palette("Set2", len(categories)),
                                        startangle=90, pctdistance=0.75)

# Draw circle for donut
centre_circle = plt.Circle((0, 0), 0.50, fc='white')
axes[1].add_artist(centre_circle)
axes[1].set_title('Market Share (Donut Chart)', fontsize=14, fontweight='bold')

# Add center text
axes[1].text(0, 0, 'Total\n100%', ha='center', va='center', fontsize=12, fontweight='bold')

plt.tight_layout()
pie_chart_path = os.path.join(SCRIPT_DIR, 'charts', '04_pie_chart.png')
plt.savefig(pie_chart_path, dpi=150, bbox_inches='tight')
plt.close()
print(f"✅ Saved: {pie_chart_path}")


# ============================================================================
# 🔹 SECTION 4: SCATTER PLOT
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 4: SCATTER PLOT")
print("=" * 60)

# Generate sample data - Salary vs Experience
np.random.seed(42)
experience = np.random.uniform(1, 15, 50)
salary = 30000 + experience * 5000 + np.random.normal(0, 10000, 50)
performance = np.random.uniform(1, 5, 50)

plt.figure(figsize=(10, 6))
scatter = plt.scatter(experience, salary, c=performance, s=100, 
                       cmap='RdYlGn', edgecolor='black', alpha=0.7)

# Add colorbar
cbar = plt.colorbar(scatter)
cbar.set_label('Performance Rating', fontsize=11)

# Add trend line
z = np.polyfit(experience, salary, 1)
p = np.poly1d(z)
plt.plot(experience, p(experience), "r--", alpha=0.8, linewidth=2, label='Trend Line')

plt.title('Salary vs Experience (colored by Performance)', fontsize=14, fontweight='bold')
plt.xlabel('Experience (Years)', fontsize=12)
plt.ylabel('Salary (₹)', fontsize=12)
plt.legend()
plt.grid(True, alpha=0.3)

scatter_path = os.path.join(SCRIPT_DIR, 'charts', '05_scatter_plot.png')
plt.savefig(scatter_path, dpi=150, bbox_inches='tight')
plt.close()
print(f"✅ Saved: {scatter_path}")


# ============================================================================
# 🔹 SECTION 5: HISTOGRAM
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 5: HISTOGRAM")
print("=" * 60)

# Generate sample data - Employee salaries
np.random.seed(42)
salaries = np.random.normal(50000, 15000, 500)  # Mean=50000, SD=15000

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Histogram 1: Basic
axes[0].hist(salaries, bins=30, color='#3498db', edgecolor='black', alpha=0.7)
axes[0].axvline(np.mean(salaries), color='red', linestyle='--', linewidth=2, label=f'Mean: ₹{np.mean(salaries):,.0f}')
axes[0].axvline(np.median(salaries), color='green', linestyle='--', linewidth=2, label=f'Median: ₹{np.median(salaries):,.0f}')
axes[0].set_title('Salary Distribution', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Salary (₹)')
axes[0].set_ylabel('Frequency')
axes[0].legend()

# Histogram 2: With KDE (Kernel Density Estimation)
axes[1].hist(salaries, bins=30, density=True, color='#e74c3c', edgecolor='black', alpha=0.5, label='Histogram')
# Add KDE line
from scipy import stats
kde_x = np.linspace(salaries.min(), salaries.max(), 100)
kde_y = stats.gaussian_kde(salaries)(kde_x)
axes[1].plot(kde_x, kde_y, color='darkred', linewidth=2, label='KDE')
axes[1].set_title('Salary Distribution with KDE', fontsize=14, fontweight='bold')
axes[1].set_xlabel('Salary (₹)')
axes[1].set_ylabel('Density')
axes[1].legend()

plt.tight_layout()
histogram_path = os.path.join(SCRIPT_DIR, 'charts', '06_histogram.png')
plt.savefig(histogram_path, dpi=150, bbox_inches='tight')
plt.close()
print(f"✅ Saved: {histogram_path}")


# ============================================================================
# 🔹 SECTION 6: BOX PLOT
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 6: BOX PLOT")
print("=" * 60)

# Generate department-wise salary data
np.random.seed(42)
departments = ['IT', 'HR', 'Sales', 'Marketing', 'Finance']
dept_salaries = {
    'IT': np.random.normal(65000, 15000, 50),
    'HR': np.random.normal(45000, 10000, 50),
    'Sales': np.random.normal(55000, 20000, 50),
    'Marketing': np.random.normal(50000, 12000, 50),
    'Finance': np.random.normal(60000, 18000, 50)
}

# Create DataFrame for Seaborn
data_list = []
for dept, salaries in dept_salaries.items():
    for sal in salaries:
        data_list.append({'Department': dept, 'Salary': sal})
salary_df = pd.DataFrame(data_list)

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Box plot 1: Matplotlib
axes[0].boxplot([dept_salaries[d] for d in departments], labels=departments, patch_artist=True)
axes[0].set_title('Salary Distribution by Department (Matplotlib)', fontsize=12, fontweight='bold')
axes[0].set_xlabel('Department')
axes[0].set_ylabel('Salary (₹)')

# Box plot 2: Seaborn (more beautiful!)
sns.boxplot(x='Department', y='Salary', data=salary_df, ax=axes[1], palette='Set2')
axes[1].set_title('Salary Distribution by Department (Seaborn)', fontsize=12, fontweight='bold')

plt.tight_layout()
boxplot_path = os.path.join(SCRIPT_DIR, 'charts', '07_boxplot.png')
plt.savefig(boxplot_path, dpi=150, bbox_inches='tight')
plt.close()
print(f"✅ Saved: {boxplot_path}")


# ============================================================================
# 🔹 SECTION 7: SEABORN STATISTICAL PLOTS
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 7: SEABORN STATISTICAL PLOTS")
print("=" * 60)

# Create sample DataFrame
np.random.seed(42)
n = 200
df = pd.DataFrame({
    'Age': np.random.randint(22, 60, n),
    'Experience': np.random.randint(1, 30, n),
    'Salary': np.random.randint(30000, 150000, n),
    'Performance': np.random.uniform(2, 5, n).round(1),
    'Department': np.random.choice(['IT', 'HR', 'Sales', 'Marketing'], n),
    'Gender': np.random.choice(['Male', 'Female'], n)
})

# Correlation heatmap
print("\n--- Correlation Heatmap ---")
plt.figure(figsize=(8, 6))
correlation = df[['Age', 'Experience', 'Salary', 'Performance']].corr()
sns.heatmap(correlation, annot=True, cmap='coolwarm', center=0, 
            square=True, linewidths=1, fmt='.2f')
plt.title('Correlation Heatmap', fontsize=14, fontweight='bold')

heatmap_path = os.path.join(SCRIPT_DIR, 'charts', '08_heatmap.png')
plt.savefig(heatmap_path, dpi=150, bbox_inches='tight')
plt.close()
print(f"✅ Saved: {heatmap_path}")

# Pair plot
print("\n--- Pair Plot ---")
pair_plot = sns.pairplot(df[['Age', 'Experience', 'Salary', 'Department']], 
                         hue='Department', diag_kind='kde', height=2.5)
pair_plot.fig.suptitle('Pair Plot - Relationships', y=1.02, fontsize=14, fontweight='bold')

pairplot_path = os.path.join(SCRIPT_DIR, 'charts', '09_pairplot.png')
pair_plot.savefig(pairplot_path, dpi=150, bbox_inches='tight')
plt.close()
print(f"✅ Saved: {pairplot_path}")

# Count plot and Violin plot
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Count plot
sns.countplot(x='Department', hue='Gender', data=df, ax=axes[0], palette='Set2')
axes[0].set_title('Employee Count by Department & Gender', fontsize=12, fontweight='bold')
axes[0].legend(title='Gender')

# Violin plot
sns.violinplot(x='Department', y='Salary', data=df, ax=axes[1], palette='husl')
axes[1].set_title('Salary Distribution by Department (Violin)', fontsize=12, fontweight='bold')

plt.tight_layout()
seaborn_plots_path = os.path.join(SCRIPT_DIR, 'charts', '10_seaborn_plots.png')
plt.savefig(seaborn_plots_path, dpi=150, bbox_inches='tight')
plt.close()
print(f"✅ Saved: {seaborn_plots_path}")


# ============================================================================
# 🔹 SECTION 8: DASHBOARD (MULTIPLE SUBPLOTS)
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 8: DASHBOARD (MULTIPLE SUBPLOTS)")
print("=" * 60)

# Create a comprehensive dashboard
fig = plt.figure(figsize=(16, 12))
fig.suptitle('📊 Sales Analytics Dashboard - 2024', fontsize=18, fontweight='bold', y=1.02)

# Subplot 1: Line chart (top-left)
ax1 = fig.add_subplot(2, 3, 1)
ax1.plot(months, sales_2024, marker='o', color='#3498db', linewidth=2)
ax1.set_title('Monthly Sales Trend')
ax1.set_xlabel('Month')
ax1.set_ylabel('Sales (₹)')
ax1.tick_params(axis='x', rotation=45)

# Subplot 2: Bar chart (top-center)
ax2 = fig.add_subplot(2, 3, 2)
ax2.bar(products, sales, color=colors, edgecolor='black')
ax2.set_title('Product-wise Sales')
ax2.tick_params(axis='x', rotation=45)

# Subplot 3: Pie chart (top-right)
ax3 = fig.add_subplot(2, 3, 3)
ax3.pie(market_share, labels=categories, autopct='%1.1f%%', colors=sns.color_palette("husl", 5))
ax3.set_title('Market Share')

# Subplot 4: Histogram (bottom-left)
ax4 = fig.add_subplot(2, 3, 4)
ax4.hist(df['Salary'], bins=20, color='#2ecc71', edgecolor='black', alpha=0.7)
ax4.axvline(df['Salary'].mean(), color='red', linestyle='--', label=f"Mean: ₹{df['Salary'].mean():,.0f}")
ax4.set_title('Salary Distribution')
ax4.legend()

# Subplot 5: Box plot (bottom-center)
ax5 = fig.add_subplot(2, 3, 5)
df.boxplot(column='Salary', by='Department', ax=ax5)
ax5.set_title('Salary by Department')
plt.suptitle('')  # Remove automatic title

# Subplot 6: Scatter plot (bottom-right)
ax6 = fig.add_subplot(2, 3, 6)
scatter = ax6.scatter(df['Experience'], df['Salary'], c=df['Performance'], 
                       cmap='RdYlGn', alpha=0.6, edgecolor='black')
ax6.set_title('Experience vs Salary')
ax6.set_xlabel('Experience')
ax6.set_ylabel('Salary')
plt.colorbar(scatter, ax=ax6, label='Performance')

plt.tight_layout()
dashboard_path = os.path.join(SCRIPT_DIR, 'charts', '11_dashboard.png')
plt.savefig(dashboard_path, dpi=150, bbox_inches='tight')
plt.close()
print(f"✅ Saved: {dashboard_path}")


# ============================================================================
# 📋 CHART TYPE REFERENCE
# ============================================================================
print("\n" + "=" * 60)
print("📋 CHART TYPE REFERENCE")
print("=" * 60)

print("""
╔═══════════════════════════════════════════════════════════════════╗
║ CHART TYPE     │ USE CASE                                        ║
╠═══════════════════════════════════════════════════════════════════╣
║ Line Plot      │ Trends over time (sales, stock prices)          ║
║ Bar Chart      │ Compare categories (product sales, regions)     ║
║ Pie Chart      │ Parts of whole (market share, budget)           ║
║ Scatter Plot   │ Relationship between 2 variables (correlation)  ║
║ Histogram      │ Distribution of numeric data (salary range)     ║
║ Box Plot       │ Distribution & outliers by category             ║
║ Heatmap        │ Correlation matrix, intensity data              ║
║ Violin Plot    │ Distribution shape by category                  ║
║ Pair Plot      │ All relationships in dataset                    ║
╚═══════════════════════════════════════════════════════════════════╝
""")


# ============================================================================
# 💡 PRACTICE EXERCISES
# ============================================================================
print("\n" + "=" * 60)
print("💡 PRACTICE EXERCISES")
print("=" * 60)

print("""
Exercise 1: Create a line plot showing:
   - Weekly website traffic for 4 weeks
   - Add markers and grid
   - Highlight the peak traffic day

Exercise 2: Create a grouped bar chart:
   - Compare 3 products across 4 regions
   - Add value labels
   - Use a professional color scheme

Exercise 3: Create a dashboard with 4 plots:
   - Revenue trend (line)
   - Category breakdown (pie)
   - Monthly comparison (bar)
   - Customer age distribution (histogram)

Exercise 4: Using Seaborn:
   - Create a heatmap of correlation
   - Create violin plots for salary by department
   - Create a pair plot colored by category
""")

print(f"\n📁 All charts saved in: {os.path.join(SCRIPT_DIR, 'charts')}")
print("\n✅ Visualization Lesson Complete!")
print("🎉 Python Libraries Complete! Move to SQL Learning!")
