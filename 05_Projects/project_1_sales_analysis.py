"""
=============================================================================
📊 PROJECT 1: SALES DATA ANALYSIS
=============================================================================
Author: Data Analyst Learning Project
Purpose: Complete sales analysis project to practice Python skills

🎯 What you will learn:
   - Loading and exploring data
   - Data cleaning techniques
   - Aggregations and grouping
   - Creating visualizations
   - Generating insights
=============================================================================
"""

# ============================================================================
# 📦 IMPORT LIBRARIES
# ============================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os

# Set display options
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

# Set style for plots
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")


# ============================================================================
# 📁 STEP 1: CREATE SAMPLE DATA
# ============================================================================
"""
In real projects, you would load data from CSV, Excel, or database.
Here we create sample data to practice.
"""

def create_sample_sales_data():
    """Create sample sales data for analysis"""
    
    np.random.seed(42)  # For reproducibility
    n_records = 1000
    
    # Date range: Jan 2023 to Dec 2024
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2024, 12, 31)
    date_range = pd.date_range(start_date, end_date, periods=n_records)
    
    # Categories and products
    categories = {
        'Electronics': ['Laptop', 'Smartphone', 'Tablet', 'Headphones', 'Smartwatch'],
        'Clothing': ['T-Shirt', 'Jeans', 'Jacket', 'Shoes', 'Dress'],
        'Home': ['Furniture', 'Kitchen Appliance', 'Decor', 'Bedding', 'Storage'],
        'Books': ['Fiction', 'Non-Fiction', 'Technical', 'Self-Help', 'Academic']
    }
    
    # Regions and cities
    region_cities = {
        'North': ['Delhi', 'Chandigarh', 'Jaipur'],
        'South': ['Bangalore', 'Chennai', 'Hyderabad'],
        'East': ['Kolkata', 'Bhubaneswar', 'Patna'],
        'West': ['Mumbai', 'Pune', 'Ahmedabad']
    }
    
    # Generate data
    data = []
    for i in range(n_records):
        category = np.random.choice(list(categories.keys()))
        product = np.random.choice(categories[category])
        region = np.random.choice(list(region_cities.keys()))
        city = np.random.choice(region_cities[region])
        
        # Price based on category
        base_price = {
            'Electronics': np.random.randint(5000, 80000),
            'Clothing': np.random.randint(500, 5000),
            'Home': np.random.randint(1000, 30000),
            'Books': np.random.randint(200, 1500)
        }
        
        price = base_price[category]
        quantity = np.random.randint(1, 5)
        discount = np.random.choice([0, 5, 10, 15, 20, 25])
        
        data.append({
            'order_id': f'ORD{10000 + i}',
            'order_date': date_range[i],
            'customer_id': f'CUST{np.random.randint(1000, 2000)}',
            'category': category,
            'product': product,
            'region': region,
            'city': city,
            'quantity': quantity,
            'unit_price': price,
            'discount_percent': discount,
            'payment_method': np.random.choice(['Credit Card', 'Debit Card', 'UPI', 'Cash', 'Net Banking'])
        })
    
    df = pd.DataFrame(data)
    
    # Calculate derived columns
    df['total_price'] = df['quantity'] * df['unit_price']
    df['discount_amount'] = df['total_price'] * df['discount_percent'] / 100
    df['final_amount'] = df['total_price'] - df['discount_amount']
    
    return df

# Create the dataset
print("📊 Creating sample sales data...")
sales_df = create_sample_sales_data()
print(f"✅ Created {len(sales_df)} sales records")


# ============================================================================
# 🔍 STEP 2: DATA EXPLORATION
# ============================================================================

print("\n" + "="*60)
print("📋 STEP 2: DATA EXPLORATION")
print("="*60)

# 2.1 Basic info
print("\n--- Dataset Shape ---")
print(f"Rows: {sales_df.shape[0]}, Columns: {sales_df.shape[1]}")

print("\n--- Column Names and Data Types ---")
print(sales_df.dtypes)

print("\n--- First 5 Rows ---")
print(sales_df.head())

print("\n--- Statistical Summary ---")
print(sales_df.describe())

print("\n--- Check for Missing Values ---")
print(sales_df.isnull().sum())

print("\n--- Unique Values in Each Column ---")
for col in ['category', 'region', 'payment_method']:
    print(f"{col}: {sales_df[col].nunique()} unique values - {sales_df[col].unique()}")


# ============================================================================
# 🧹 STEP 3: DATA CLEANING
# ============================================================================

print("\n" + "="*60)
print("🧹 STEP 3: DATA CLEANING")
print("="*60)

# 3.1 Extract date parts
sales_df['year'] = sales_df['order_date'].dt.year
sales_df['month'] = sales_df['order_date'].dt.month
sales_df['month_name'] = sales_df['order_date'].dt.month_name()
sales_df['quarter'] = sales_df['order_date'].dt.quarter
sales_df['day_of_week'] = sales_df['order_date'].dt.day_name()
sales_df['is_weekend'] = sales_df['order_date'].dt.dayofweek >= 5

print("✅ Added date-related columns")
print(sales_df[['order_date', 'year', 'month_name', 'quarter', 'day_of_week']].head())


# ============================================================================
# 📊 STEP 4: DATA ANALYSIS
# ============================================================================

print("\n" + "="*60)
print("📊 STEP 4: DATA ANALYSIS")
print("="*60)

# 4.1 Total Revenue
total_revenue = sales_df['final_amount'].sum()
print(f"\n💰 Total Revenue: ₹{total_revenue:,.2f}")

# 4.2 Revenue by Category
print("\n--- Revenue by Category ---")
category_revenue = sales_df.groupby('category')['final_amount'].agg(['sum', 'mean', 'count'])
category_revenue.columns = ['Total Revenue', 'Avg Order Value', 'Order Count']
category_revenue = category_revenue.sort_values('Total Revenue', ascending=False)
print(category_revenue)

# 4.3 Revenue by Region
print("\n--- Revenue by Region ---")
region_revenue = sales_df.groupby('region').agg({
    'final_amount': 'sum',
    'order_id': 'count',
    'quantity': 'sum'
}).rename(columns={
    'final_amount': 'Total Revenue',
    'order_id': 'Order Count',
    'quantity': 'Items Sold'
})
print(region_revenue.sort_values('Total Revenue', ascending=False))

# 4.4 Monthly Trend
print("\n--- Monthly Revenue Trend ---")
monthly_revenue = sales_df.groupby(['year', 'month']).agg({
    'final_amount': 'sum',
    'order_id': 'count'
}).reset_index()
monthly_revenue.columns = ['Year', 'Month', 'Revenue', 'Orders']
print(monthly_revenue.tail(12))

# 4.5 Top Products
print("\n--- Top 10 Products by Revenue ---")
top_products = sales_df.groupby('product')['final_amount'].sum().sort_values(ascending=False).head(10)
print(top_products)

# 4.6 Payment Method Analysis
print("\n--- Payment Method Distribution ---")
payment_dist = sales_df.groupby('payment_method').agg({
    'order_id': 'count',
    'final_amount': 'sum'
}).rename(columns={'order_id': 'Orders', 'final_amount': 'Revenue'})
payment_dist['Avg Order Value'] = payment_dist['Revenue'] / payment_dist['Orders']
print(payment_dist.sort_values('Orders', ascending=False))

# 4.7 Weekend vs Weekday Analysis
print("\n--- Weekend vs Weekday Sales ---")
weekend_analysis = sales_df.groupby('is_weekend').agg({
    'order_id': 'count',
    'final_amount': 'sum'
}).rename(columns={'order_id': 'Orders', 'final_amount': 'Revenue'})
weekend_analysis.index = ['Weekday', 'Weekend']
print(weekend_analysis)


# ============================================================================
# 📈 STEP 5: DATA VISUALIZATION
# ============================================================================

print("\n" + "="*60)
print("📈 STEP 5: DATA VISUALIZATION")
print("="*60)

# Create output folder
output_folder = 'charts'
os.makedirs(output_folder, exist_ok=True)

# 5.1 Revenue by Category (Bar Chart)
plt.figure(figsize=(10, 6))
category_revenue['Total Revenue'].plot(kind='bar', color='steelblue', edgecolor='black')
plt.title('Revenue by Category', fontsize=14, fontweight='bold')
plt.xlabel('Category')
plt.ylabel('Revenue (₹)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(f'{output_folder}/01_revenue_by_category.png', dpi=150)
plt.close()
print("✅ Saved: 01_revenue_by_category.png")

# 5.2 Monthly Revenue Trend (Line Chart)
plt.figure(figsize=(12, 6))
sales_df.groupby(sales_df['order_date'].dt.to_period('M'))['final_amount'].sum().plot(
    kind='line', marker='o', color='green', linewidth=2
)
plt.title('Monthly Revenue Trend', fontsize=14, fontweight='bold')
plt.xlabel('Month')
plt.ylabel('Revenue (₹)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(f'{output_folder}/02_monthly_trend.png', dpi=150)
plt.close()
print("✅ Saved: 02_monthly_trend.png")

# 5.3 Revenue by Region (Pie Chart)
plt.figure(figsize=(8, 8))
region_revenue['Total Revenue'].plot(
    kind='pie', 
    autopct='%1.1f%%',
    colors=['#ff9999','#66b3ff','#99ff99','#ffcc99'],
    startangle=90
)
plt.title('Revenue Distribution by Region', fontsize=14, fontweight='bold')
plt.ylabel('')
plt.tight_layout()
plt.savefig(f'{output_folder}/03_revenue_by_region_pie.png', dpi=150)
plt.close()
print("✅ Saved: 03_revenue_by_region_pie.png")

# 5.4 Top 10 Products (Horizontal Bar)
plt.figure(figsize=(10, 8))
top_products.plot(kind='barh', color='coral', edgecolor='black')
plt.title('Top 10 Products by Revenue', fontsize=14, fontweight='bold')
plt.xlabel('Revenue (₹)')
plt.ylabel('Product')
plt.tight_layout()
plt.savefig(f'{output_folder}/04_top_products.png', dpi=150)
plt.close()
print("✅ Saved: 04_top_products.png")

# 5.5 Category-Region Heatmap
plt.figure(figsize=(10, 6))
heatmap_data = sales_df.pivot_table(
    values='final_amount', 
    index='category', 
    columns='region', 
    aggfunc='sum'
)
sns.heatmap(heatmap_data, annot=True, fmt='.0f', cmap='YlOrRd', linewidths=0.5)
plt.title('Revenue Heatmap: Category vs Region', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig(f'{output_folder}/05_category_region_heatmap.png', dpi=150)
plt.close()
print("✅ Saved: 05_category_region_heatmap.png")

# 5.6 Payment Method Distribution
plt.figure(figsize=(10, 6))
payment_counts = sales_df['payment_method'].value_counts()
plt.bar(payment_counts.index, payment_counts.values, color='mediumpurple', edgecolor='black')
plt.title('Order Count by Payment Method', fontsize=14, fontweight='bold')
plt.xlabel('Payment Method')
plt.ylabel('Number of Orders')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(f'{output_folder}/06_payment_methods.png', dpi=150)
plt.close()
print("✅ Saved: 06_payment_methods.png")

# 5.7 Quarterly Comparison
plt.figure(figsize=(10, 6))
quarterly_data = sales_df.groupby(['year', 'quarter'])['final_amount'].sum().unstack(level=0)
quarterly_data.plot(kind='bar', edgecolor='black')
plt.title('Quarterly Revenue Comparison (2023 vs 2024)', fontsize=14, fontweight='bold')
plt.xlabel('Quarter')
plt.ylabel('Revenue (₹)')
plt.legend(title='Year')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(f'{output_folder}/07_quarterly_comparison.png', dpi=150)
plt.close()
print("✅ Saved: 07_quarterly_comparison.png")


# ============================================================================
# 📋 STEP 6: GENERATE REPORT
# ============================================================================

print("\n" + "="*60)
print("📋 STEP 6: SUMMARY REPORT")
print("="*60)

# Calculate key metrics
total_orders = len(sales_df)
total_revenue = sales_df['final_amount'].sum()
avg_order_value = sales_df['final_amount'].mean()
total_discount = sales_df['discount_amount'].sum()
items_sold = sales_df['quantity'].sum()

# Best performers
best_category = category_revenue['Total Revenue'].idxmax()
best_region = region_revenue['Total Revenue'].idxmax()
best_product = top_products.idxmax()
popular_payment = payment_counts.idxmax()

print(f"""
╔══════════════════════════════════════════════════════════════════════════╗
║                    📊 SALES ANALYSIS REPORT                               ║
╠══════════════════════════════════════════════════════════════════════════╣
║                                                                           ║
║  📈 KEY METRICS                                                           ║
║  ─────────────────────────────────────────────────────────────────────── ║
║  • Total Orders:         {total_orders:,}                                          ║
║  • Total Revenue:        ₹{total_revenue:,.2f}                               ║
║  • Average Order Value:  ₹{avg_order_value:,.2f}                              ║
║  • Total Discount Given: ₹{total_discount:,.2f}                               ║
║  • Items Sold:           {items_sold:,}                                          ║
║                                                                           ║
║  🏆 TOP PERFORMERS                                                        ║
║  ─────────────────────────────────────────────────────────────────────── ║
║  • Best Category:        {best_category}                                       ║
║  • Best Region:          {best_region}                                            ║
║  • Best Product:         {best_product}                                     ║
║  • Popular Payment:      {popular_payment}                                     ║
║                                                                           ║
║  📊 CHARTS GENERATED                                                      ║
║  ─────────────────────────────────────────────────────────────────────── ║
║  • 7 visualization charts saved to 'charts/' folder                      ║
║                                                                           ║
╚══════════════════════════════════════════════════════════════════════════╝
""")

# Export data to CSV
sales_df.to_csv('sales_data_analyzed.csv', index=False)
print("✅ Data exported to: sales_data_analyzed.csv")


# ============================================================================
# 💡 PRACTICE EXERCISES
# ============================================================================

print("\n" + "="*60)
print("💡 PRACTICE EXERCISES FOR YOU")
print("="*60)

print("""
Try these exercises to practice:

1. ANALYSIS:
   - Find the top 5 cities by revenue
   - Calculate month-over-month growth rate
   - Find which day of week has highest sales
   - Analyze discount impact on sales

2. VISUALIZATION:
   - Create a box plot of order values by category
   - Create a stacked bar chart of category sales by region
   - Create a scatter plot of quantity vs discount

3. REPORTING:
   - Create a year-over-year comparison
   - Identify underperforming products
   - Find customer purchase patterns

4. ADVANCED:
   - Create a complete dashboard with subplots
   - Add moving averages to trend lines
   - Perform cohort analysis by month
""")

print("\n✅ Project 1 Complete! Check the 'charts' folder for visualizations.")
