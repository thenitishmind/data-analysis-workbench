"""
=============================================================================
📚 PYTHON LIBRARIES - LESSON 2: PANDAS
=============================================================================
Author: Data Analyst Learning Project
Purpose: Learn Pandas - THE MOST IMPORTANT library for Data Analysis!

🎯 What you will learn:
   - DataFrames and Series
   - Reading/Writing data files
   - Data selection and filtering
   - Data cleaning
   - Grouping and aggregation
   - Data transformation
   
⚠️ INSTALL FIRST: pip install pandas openpyxl
=============================================================================
"""

import pandas as pd
import numpy as np
import os

# Get the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# ============================================================================
# 🔹 SECTION 1: SERIES AND DATAFRAME
# ============================================================================
print("=" * 70)
print("🔹 SECTION 1: SERIES AND DATAFRAME")
print("=" * 70)

# Series = 1D labeled array (like a column)
print("\n--- Series ---")
sales = pd.Series([1500, 1800, 1200, 2200, 1600])
print(f"Sales Series:\n{sales}")
print(f"\nWith custom index:")
sales = pd.Series([1500, 1800, 1200, 2200, 1600], 
                  index=['Mon', 'Tue', 'Wed', 'Thu', 'Fri'])
print(sales)
print(f"\nTuesday sales: {sales['Tue']}")

# DataFrame = 2D labeled table (most used!)
print("\n--- DataFrame ---")
data = {
    'Name': ['Rahul', 'Priya', 'Amit', 'Sneha', 'Vikram'],
    'Department': ['IT', 'HR', 'Sales', 'Marketing', 'IT'],
    'Salary': [50000, 45000, 55000, 48000, 52000],
    'Experience': [3, 5, 2, 4, 6],
    'City': ['Mumbai', 'Delhi', 'Bangalore', 'Mumbai', 'Pune']
}

df = pd.DataFrame(data)
print(df)

# Basic DataFrame info
print(f"\n📋 DataFrame Info:")
print(f"Shape: {df.shape} (rows, columns)")
print(f"Columns: {list(df.columns)}")
print(f"Data types:\n{df.dtypes}")


# ============================================================================
# 🔹 SECTION 2: READING AND WRITING DATA
# ============================================================================
print("\n" + "=" * 70)
print("🔹 SECTION 2: READING AND WRITING DATA")
print("=" * 70)

# Save to CSV
csv_path = os.path.join(SCRIPT_DIR, "employees_data.csv")
df.to_csv(csv_path, index=False)
print(f"✅ Saved to CSV: {csv_path}")

# Read from CSV
df_from_csv = pd.read_csv(csv_path)
print(f"\n📖 Read from CSV:\n{df_from_csv.head()}")

# Save to Excel
excel_path = os.path.join(SCRIPT_DIR, "employees_data.xlsx")
df.to_excel(excel_path, index=False, sheet_name='Employees')
print(f"\n✅ Saved to Excel: {excel_path}")

# Save to JSON
json_path = os.path.join(SCRIPT_DIR, "employees_data.json")
df.to_json(json_path, orient='records', indent=2)
print(f"✅ Saved to JSON: {json_path}")

print("""
📌 Common file reading functions:
   pd.read_csv('file.csv')
   pd.read_excel('file.xlsx')
   pd.read_json('file.json')
   pd.read_sql(query, connection)
""")


# ============================================================================
# 🔹 SECTION 3: EXPLORING DATA
# ============================================================================
print("\n" + "=" * 70)
print("🔹 SECTION 3: EXPLORING DATA")
print("=" * 70)

# Create larger sample dataset
np.random.seed(42)
n_records = 100

large_df = pd.DataFrame({
    'employee_id': range(1001, 1001 + n_records),
    'name': [f'Employee_{i}' for i in range(1, n_records + 1)],
    'department': np.random.choice(['IT', 'HR', 'Sales', 'Marketing', 'Finance'], n_records),
    'salary': np.random.randint(30000, 100000, n_records),
    'experience': np.random.randint(1, 15, n_records),
    'rating': np.random.uniform(2.5, 5.0, n_records).round(1),
    'city': np.random.choice(['Mumbai', 'Delhi', 'Bangalore', 'Pune', 'Chennai'], n_records)
})

# Add some missing values for practice
large_df.loc[5, 'salary'] = np.nan
large_df.loc[10, 'rating'] = np.nan
large_df.loc[15, 'department'] = np.nan

print("Sample Data (first 5 rows):")
print(large_df.head())

print("\nLast 3 rows:")
print(large_df.tail(3))

print("\n📋 DataFrame Info:")
print(f"Shape: {large_df.shape}")
large_df.info()

print("\n📊 Statistical Summary:")
print(large_df.describe())

print("\n📊 Value Counts (Department):")
print(large_df['department'].value_counts())

print("\n📊 Unique Values:")
print(f"Departments: {large_df['department'].unique()}")
print(f"Number of cities: {large_df['city'].nunique()}")


# ============================================================================
# 🔹 SECTION 4: DATA SELECTION
# ============================================================================
print("\n" + "=" * 70)
print("🔹 SECTION 4: DATA SELECTION")
print("=" * 70)

# Select columns
print("--- Select Single Column ---")
print(large_df['name'].head())

print("\n--- Select Multiple Columns ---")
print(large_df[['name', 'salary', 'department']].head())

# Select rows by index
print("\n--- Select Rows by Index (iloc) ---")
print(large_df.iloc[0])     # First row
print("\nRows 2-5:")
print(large_df.iloc[2:6])   # Rows 2 to 5

# Select by label (loc)
print("\n--- Select by Label (loc) ---")
print(large_df.loc[0, 'name'])  # Row 0, column 'name'
print(large_df.loc[0:2, ['name', 'salary']])  # Multiple rows and columns

# Conditional selection (filtering) - VERY IMPORTANT!
print("\n--- Filtering ---")

# Single condition
high_earners = large_df[large_df['salary'] > 80000]
print(f"Employees with salary > 80000: {len(high_earners)}")
print(high_earners[['name', 'department', 'salary']].head())

# Multiple conditions (use & for AND, | for OR)
it_high_earners = large_df[
    (large_df['department'] == 'IT') & 
    (large_df['salary'] > 60000)
]
print(f"\nIT employees with salary > 60000: {len(it_high_earners)}")

# Using query method (cleaner syntax)
result = large_df.query('salary > 70000 and rating > 4.0')
print(f"\nHigh salary AND high rating: {len(result)}")

# isin() for multiple values
mumbai_delhi = large_df[large_df['city'].isin(['Mumbai', 'Delhi'])]
print(f"\nEmployees in Mumbai or Delhi: {len(mumbai_delhi)}")


# ============================================================================
# 🔹 SECTION 5: DATA CLEANING
# ============================================================================
print("\n" + "=" * 70)
print("🔹 SECTION 5: DATA CLEANING (VERY IMPORTANT!)")
print("=" * 70)

# Check for missing values
print("--- Missing Values ---")
print(large_df.isnull().sum())

# Fill missing values
df_cleaned = large_df.copy()

# Fill numeric with mean
df_cleaned['salary'].fillna(df_cleaned['salary'].mean(), inplace=True)
df_cleaned['rating'].fillna(df_cleaned['rating'].median(), inplace=True)

# Fill categorical with mode (most common)
df_cleaned['department'].fillna(df_cleaned['department'].mode()[0], inplace=True)

print("\nAfter filling missing values:")
print(df_cleaned.isnull().sum())

# Remove duplicates
print(f"\n--- Duplicates ---")
print(f"Duplicates: {df_cleaned.duplicated().sum()}")
df_cleaned = df_cleaned.drop_duplicates()

# Rename columns
df_renamed = df_cleaned.rename(columns={
    'employee_id': 'emp_id',
    'salary': 'monthly_salary'
})
print(f"\nRenamed columns: {list(df_renamed.columns)}")

# Change data types
df_cleaned['employee_id'] = df_cleaned['employee_id'].astype(str)
print(f"\nChanged employee_id to string: {df_cleaned['employee_id'].dtype}")

# String operations
print("\n--- String Operations ---")
df_cleaned['name_upper'] = df_cleaned['name'].str.upper()
df_cleaned['city_first_3'] = df_cleaned['city'].str[:3]
print(df_cleaned[['name', 'name_upper', 'city', 'city_first_3']].head())


# ============================================================================
# 🔹 SECTION 6: GROUPING AND AGGREGATION
# ============================================================================
print("\n" + "=" * 70)
print("🔹 SECTION 6: GROUPING AND AGGREGATION")
print("=" * 70)

# Group by single column
print("--- Group by Department ---")
dept_stats = large_df.groupby('department').agg({
    'salary': ['mean', 'min', 'max', 'count'],
    'rating': 'mean',
    'experience': 'mean'
}).round(2)
print(dept_stats)

# Simpler aggregation
print("\n--- Average Salary by Department ---")
print(large_df.groupby('department')['salary'].mean().round(2))

# Group by multiple columns
print("\n--- Group by Department and City ---")
multi_group = large_df.groupby(['department', 'city'])['salary'].mean().round(2)
print(multi_group.head(10))

# Pivot table (like Excel pivot tables!)
print("\n--- Pivot Table ---")
pivot = pd.pivot_table(
    large_df,
    values='salary',
    index='department',
    columns='city',
    aggfunc='mean'
).round(0)
print(pivot)


# ============================================================================
# 🔹 SECTION 7: DATA TRANSFORMATION
# ============================================================================
print("\n" + "=" * 70)
print("🔹 SECTION 7: DATA TRANSFORMATION")
print("=" * 70)

# Create new columns
df_transformed = large_df.copy()

# Calculate new values
df_transformed['annual_salary'] = df_transformed['salary'] * 12
df_transformed['salary_per_exp'] = (df_transformed['salary'] / df_transformed['experience']).round(2)

print("--- New Calculated Columns ---")
print(df_transformed[['name', 'salary', 'experience', 'annual_salary', 'salary_per_exp']].head())

# Apply custom function
def categorize_salary(salary):
    if pd.isna(salary):
        return 'Unknown'
    elif salary >= 80000:
        return 'High'
    elif salary >= 50000:
        return 'Medium'
    else:
        return 'Low'

df_transformed['salary_category'] = df_transformed['salary'].apply(categorize_salary)
print("\n--- Salary Categories ---")
print(df_transformed['salary_category'].value_counts())

# Apply with lambda
df_transformed['rating_status'] = df_transformed['rating'].apply(
    lambda x: 'Excellent' if x >= 4.5 else ('Good' if x >= 3.5 else 'Needs Improvement')
)
print("\n--- Rating Status ---")
print(df_transformed['rating_status'].value_counts())

# Sorting
print("\n--- Sorting ---")
sorted_df = df_transformed.sort_values('salary', ascending=False)
print("Top 5 highest salaries:")
print(sorted_df[['name', 'department', 'salary']].head())

# Sort by multiple columns
sorted_multi = df_transformed.sort_values(['department', 'salary'], ascending=[True, False])
print("\nSorted by department then salary:")
print(sorted_multi[['name', 'department', 'salary']].head(10))


# ============================================================================
# 🔹 SECTION 8: MERGING AND JOINING
# ============================================================================
print("\n" + "=" * 70)
print("🔹 SECTION 8: MERGING AND JOINING")
print("=" * 70)

# Create sample dataframes
employees = pd.DataFrame({
    'emp_id': [1, 2, 3, 4, 5],
    'name': ['Rahul', 'Priya', 'Amit', 'Sneha', 'Vikram'],
    'dept_id': [101, 102, 101, 103, 102]
})

departments = pd.DataFrame({
    'dept_id': [101, 102, 103, 104],
    'dept_name': ['IT', 'HR', 'Sales', 'Marketing'],
    'budget': [500000, 200000, 400000, 300000]
})

print("Employees:")
print(employees)
print("\nDepartments:")
print(departments)

# Inner join (only matching rows)
merged = pd.merge(employees, departments, on='dept_id', how='inner')
print("\n--- Inner Join ---")
print(merged)

# Left join (all from left, matching from right)
left_merged = pd.merge(employees, departments, on='dept_id', how='left')
print("\n--- Left Join ---")
print(left_merged)

# Concatenating DataFrames
df1 = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
df2 = pd.DataFrame({'A': [5, 6], 'B': [7, 8]})
concatenated = pd.concat([df1, df2], ignore_index=True)
print("\n--- Concatenated ---")
print(concatenated)


# ============================================================================
# 🔹 SECTION 9: PRACTICAL EXAMPLE - SALES ANALYSIS
# ============================================================================
print("\n" + "=" * 70)
print("🔹 SECTION 9: PRACTICAL SALES ANALYSIS")
print("=" * 70)

# Create sales data
np.random.seed(42)
dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
n_sales = len(dates)

sales_df = pd.DataFrame({
    'date': dates,
    'product': np.random.choice(['Laptop', 'Phone', 'Tablet', 'Watch', 'Earbuds'], n_sales),
    'quantity': np.random.randint(1, 20, n_sales),
    'unit_price': np.random.choice([50000, 20000, 30000, 10000, 5000], n_sales),
    'region': np.random.choice(['North', 'South', 'East', 'West'], n_sales)
})

# Calculate revenue
sales_df['revenue'] = sales_df['quantity'] * sales_df['unit_price']

# Extract date components
sales_df['month'] = sales_df['date'].dt.month
sales_df['month_name'] = sales_df['date'].dt.month_name()
sales_df['quarter'] = sales_df['date'].dt.quarter
sales_df['day_name'] = sales_df['date'].dt.day_name()

print("Sales Data Sample:")
print(sales_df.head(10))

# Analysis
print("\n" + "=" * 50)
print("📊 SALES ANALYSIS REPORT")
print("=" * 50)

print(f"\n📌 Total Revenue: ₹{sales_df['revenue'].sum():,.0f}")
print(f"📌 Total Quantity Sold: {sales_df['quantity'].sum():,}")
print(f"📌 Average Order Value: ₹{sales_df['revenue'].mean():,.2f}")

print("\n📊 Revenue by Product:")
product_revenue = sales_df.groupby('product')['revenue'].sum().sort_values(ascending=False)
for product, rev in product_revenue.items():
    print(f"   {product}: ₹{rev:,.0f}")

print("\n📊 Revenue by Region:")
region_revenue = sales_df.groupby('region')['revenue'].sum().sort_values(ascending=False)
for region, rev in region_revenue.items():
    print(f"   {region}: ₹{rev:,.0f}")

print("\n📊 Monthly Trend:")
monthly = sales_df.groupby('month_name')['revenue'].sum()
# Reorder by month
month_order = ['January', 'February', 'March', 'April', 'May', 'June', 
               'July', 'August', 'September', 'October', 'November', 'December']
monthly = monthly.reindex(month_order)
for month, rev in monthly.items():
    print(f"   {month}: ₹{rev:,.0f}")

print("\n📊 Quarterly Performance:")
quarterly = sales_df.groupby('quarter')['revenue'].sum()
for q, rev in quarterly.items():
    print(f"   Q{q}: ₹{rev:,.0f}")

# Save analysis
sales_csv_path = os.path.join(SCRIPT_DIR, "sales_analysis.csv")
sales_df.to_csv(sales_csv_path, index=False)
print(f"\n✅ Saved sales data to: {sales_csv_path}")


# ============================================================================
# 💡 PRACTICE EXERCISES
# ============================================================================
print("\n" + "=" * 70)
print("💡 PRACTICE EXERCISES")
print("=" * 70)

print("""
Exercise 1: Load the employees_data.csv and:
   - Find employees with experience > 5
   - Calculate average salary by city
   - Find top 3 highest-rated employees

Exercise 2: Using the sales data:
   - Find the best-selling product
   - Find the worst-performing region
   - Compare weekday vs weekend sales

Exercise 3: Data Cleaning Challenge:
   - Create a dataset with missing values and duplicates
   - Clean it (fill missing, remove duplicates)
   - Add calculated columns
   - Export to Excel with multiple sheets

Exercise 4: Merge Practice:
   - Create a products table with product_id and category
   - Merge with sales data
   - Analyze revenue by category
""")

print("\n✅ Pandas Lesson Complete! Move to 03_matplotlib_seaborn.py")
