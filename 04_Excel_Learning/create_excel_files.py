"""
=============================================================================
📊 CREATE EXCEL FILES FOR PRACTICE
=============================================================================
Run this script to generate Excel files for practicing data analysis.
Make sure you have pandas and openpyxl installed:
    pip install pandas openpyxl
=============================================================================
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

# Create output folder
output_folder = "sample_data"
os.makedirs(output_folder, exist_ok=True)

print("📊 Creating Excel files for practice...\n")

# ============================================================================
# 1. SALES DATA EXCEL
# ============================================================================

np.random.seed(42)

# Generate sales data
n_records = 500
dates = pd.date_range(start='2024-01-01', end='2024-12-31', periods=n_records)

sales_data = {
    'Order_ID': [f'ORD{1000+i}' for i in range(n_records)],
    'Order_Date': dates,
    'Customer_Name': np.random.choice([
        'Rahul Sharma', 'Priya Patel', 'Amit Kumar', 'Sneha Gupta', 
        'Vikram Singh', 'Neha Reddy', 'Karthik Nair', 'Anita Desai',
        'Rajesh Verma', 'Meera Iyer', 'Arjun Menon', 'Divya Pillai'
    ], n_records),
    'Region': np.random.choice(['North', 'South', 'East', 'West'], n_records),
    'City': np.random.choice([
        'Mumbai', 'Delhi', 'Bangalore', 'Chennai', 'Kolkata', 
        'Hyderabad', 'Pune', 'Ahmedabad', 'Jaipur', 'Lucknow'
    ], n_records),
    'Product_Category': np.random.choice([
        'Electronics', 'Clothing', 'Home & Kitchen', 'Books', 'Sports'
    ], n_records),
    'Product_Name': np.random.choice([
        'Laptop', 'Smartphone', 'Headphones', 'T-Shirt', 'Jeans',
        'Mixer', 'Cookware', 'Novel', 'Textbook', 'Cricket Bat'
    ], n_records),
    'Quantity': np.random.randint(1, 10, n_records),
    'Unit_Price': np.random.choice([500, 1000, 2500, 5000, 10000, 25000, 50000], n_records),
    'Discount_Percent': np.random.choice([0, 5, 10, 15, 20, 25], n_records),
    'Payment_Method': np.random.choice(['Credit Card', 'Debit Card', 'UPI', 'Cash', 'Net Banking'], n_records),
    'Salesperson': np.random.choice(['Raj', 'Priya', 'Amit', 'Neha', 'Vikram'], n_records)
}

sales_df = pd.DataFrame(sales_data)
sales_df['Total_Amount'] = sales_df['Quantity'] * sales_df['Unit_Price']
sales_df['Discount_Amount'] = sales_df['Total_Amount'] * sales_df['Discount_Percent'] / 100
sales_df['Final_Amount'] = sales_df['Total_Amount'] - sales_df['Discount_Amount']

# Save to Excel
sales_df.to_excel(f'{output_folder}/01_sales_data.xlsx', index=False, sheet_name='Sales')
print("✅ Created: 01_sales_data.xlsx (500 sales records)")


# ============================================================================
# 2. EMPLOYEE DATA EXCEL
# ============================================================================

employees_data = {
    'Employee_ID': [f'EMP{100+i}' for i in range(50)],
    'Name': [
        'Rajesh Kumar', 'Priya Sharma', 'Amit Patel', 'Sneha Gupta', 'Vikram Singh',
        'Neha Reddy', 'Rahul Verma', 'Anita Desai', 'Karthik Nair', 'Meera Iyer',
        'Arjun Menon', 'Divya Pillai', 'Sunita Rao', 'Deepak Joshi', 'Lakshmi K',
        'Ravi Shankar', 'Pooja Mehta', 'Sanjay Kapoor', 'Kavitha S', 'Mohan Das',
        'Arun Sharma', 'Bhavna Patel', 'Chetan Kumar', 'Deepa Nair', 'Eshan Gupta',
        'Fatima Khan', 'Gaurav Singh', 'Hema Reddy', 'Irfan Ahmed', 'Jaya Krishnan',
        'Kartik Mehta', 'Lata Deshmukh', 'Manish Tiwari', 'Nisha Agarwal', 'Om Prakash',
        'Padma Lakshmi', 'Qasim Ali', 'Rekha Menon', 'Suresh Babu', 'Tara Singh',
        'Uma Devi', 'Vinod Kumar', 'Wahid Khan', 'Xavier Thomas', 'Yamini Rao',
        'Zara Sheikh', 'Aditya Verma', 'Bindu Sharma', 'Chandra Prakash', 'Durga Prasad'
    ],
    'Department': np.random.choice([
        'Engineering', 'Sales', 'Marketing', 'HR', 'Finance', 'IT Support'
    ], 50),
    'Position': np.random.choice([
        'Manager', 'Senior', 'Junior', 'Executive', 'Analyst', 'Specialist'
    ], 50),
    'Salary': np.random.choice([35000, 45000, 55000, 65000, 75000, 85000, 95000, 120000], 50),
    'Join_Date': pd.date_range(start='2019-01-01', periods=50, freq='M'),
    'Age': np.random.randint(22, 55, 50),
    'Gender': np.random.choice(['Male', 'Female'], 50),
    'City': np.random.choice(['Mumbai', 'Delhi', 'Bangalore', 'Chennai', 'Hyderabad'], 50),
    'Performance_Score': np.random.randint(1, 6, 50),
    'Projects_Completed': np.random.randint(5, 50, 50)
}

employees_df = pd.DataFrame(employees_data)
employees_df.to_excel(f'{output_folder}/02_employee_data.xlsx', index=False, sheet_name='Employees')
print("✅ Created: 02_employee_data.xlsx (50 employee records)")


# ============================================================================
# 3. PRODUCT INVENTORY EXCEL
# ============================================================================

products_data = {
    'Product_ID': [f'PROD{100+i}' for i in range(30)],
    'Product_Name': [
        'Laptop Pro', 'Smartphone X', 'Wireless Mouse', 'Bluetooth Headphones', 'USB Hub',
        'Mechanical Keyboard', 'Monitor 24"', 'Webcam HD', 'External SSD', 'Power Bank',
        'Cotton T-Shirt', 'Denim Jeans', 'Formal Shirt', 'Sports Shoes', 'Winter Jacket',
        'Coffee Maker', 'Air Fryer', 'Mixer Grinder', 'Induction Cooktop', 'Water Purifier',
        'Python Book', 'SQL Guide', 'Data Science Handbook', 'Excel Mastery', 'Statistics 101',
        'Cricket Bat', 'Football', 'Yoga Mat', 'Dumbbells', 'Skipping Rope'
    ],
    'Category': [
        'Electronics', 'Electronics', 'Electronics', 'Electronics', 'Electronics',
        'Electronics', 'Electronics', 'Electronics', 'Electronics', 'Electronics',
        'Clothing', 'Clothing', 'Clothing', 'Clothing', 'Clothing',
        'Home & Kitchen', 'Home & Kitchen', 'Home & Kitchen', 'Home & Kitchen', 'Home & Kitchen',
        'Books', 'Books', 'Books', 'Books', 'Books',
        'Sports', 'Sports', 'Sports', 'Sports', 'Sports'
    ],
    'Cost_Price': [45000, 25000, 600, 1500, 1200, 3000, 12000, 2500, 5000, 800,
                   300, 800, 600, 2000, 2500, 2500, 4000, 3000, 2500, 8000,
                   400, 350, 500, 300, 250, 1500, 800, 500, 1800, 200],
    'Selling_Price': [55000, 32000, 900, 2200, 1800, 4500, 15000, 3500, 7000, 1200,
                      500, 1200, 900, 3000, 4000, 3500, 6000, 4500, 3500, 12000,
                      550, 500, 700, 450, 350, 2200, 1200, 800, 2800, 350],
    'Stock_Quantity': np.random.randint(10, 200, 30),
    'Reorder_Level': np.random.randint(10, 30, 30),
    'Supplier': np.random.choice(['TechCorp', 'FashionHub', 'HomeApply', 'BookWorld', 'SportMax'], 30),
    'Last_Restocked': pd.date_range(start='2024-10-01', periods=30, freq='D')
}

products_df = pd.DataFrame(products_data)
products_df['Profit_Margin'] = ((products_df['Selling_Price'] - products_df['Cost_Price']) / 
                                 products_df['Cost_Price'] * 100).round(2)
products_df.to_excel(f'{output_folder}/03_product_inventory.xlsx', index=False, sheet_name='Inventory')
print("✅ Created: 03_product_inventory.xlsx (30 products)")


# ============================================================================
# 4. CUSTOMER DATA EXCEL
# ============================================================================

customers_data = {
    'Customer_ID': [f'CUST{1000+i}' for i in range(100)],
    'Customer_Name': [f'Customer_{i+1}' for i in range(100)],
    'Email': [f'customer{i+1}@email.com' for i in range(100)],
    'Phone': [f'98{np.random.randint(10000000, 99999999)}' for _ in range(100)],
    'City': np.random.choice([
        'Mumbai', 'Delhi', 'Bangalore', 'Chennai', 'Kolkata',
        'Hyderabad', 'Pune', 'Ahmedabad', 'Jaipur', 'Lucknow'
    ], 100),
    'State': np.random.choice([
        'Maharashtra', 'Delhi', 'Karnataka', 'Tamil Nadu', 'West Bengal',
        'Telangana', 'Gujarat', 'Rajasthan', 'Uttar Pradesh'
    ], 100),
    'Registration_Date': pd.date_range(start='2023-01-01', periods=100, freq='W'),
    'Customer_Type': np.random.choice(['Regular', 'Premium', 'VIP'], 100, p=[0.6, 0.3, 0.1]),
    'Total_Orders': np.random.randint(1, 50, 100),
    'Total_Spent': np.random.randint(5000, 500000, 100),
    'Last_Purchase_Date': pd.date_range(start='2024-06-01', periods=100, freq='D'),
    'Loyalty_Points': np.random.randint(100, 10000, 100)
}

customers_df = pd.DataFrame(customers_data)
customers_df.to_excel(f'{output_folder}/04_customer_data.xlsx', index=False, sheet_name='Customers')
print("✅ Created: 04_customer_data.xlsx (100 customers)")


# ============================================================================
# 5. MONTHLY EXPENSES EXCEL (for budgeting practice)
# ============================================================================

months = ['January', 'February', 'March', 'April', 'May', 'June',
          'July', 'August', 'September', 'October', 'November', 'December']

expenses_data = {
    'Month': months,
    'Rent': [25000] * 12,
    'Utilities': np.random.randint(2000, 5000, 12),
    'Groceries': np.random.randint(8000, 15000, 12),
    'Transportation': np.random.randint(3000, 8000, 12),
    'Entertainment': np.random.randint(2000, 6000, 12),
    'Shopping': np.random.randint(5000, 20000, 12),
    'Healthcare': np.random.randint(1000, 5000, 12),
    'Education': np.random.randint(2000, 10000, 12),
    'Savings': np.random.randint(10000, 30000, 12),
    'Miscellaneous': np.random.randint(1000, 5000, 12)
}

expenses_df = pd.DataFrame(expenses_data)
expenses_df['Total_Expenses'] = expenses_df.iloc[:, 1:10].sum(axis=1)
expenses_df.to_excel(f'{output_folder}/05_monthly_expenses.xlsx', index=False, sheet_name='Expenses')
print("✅ Created: 05_monthly_expenses.xlsx (12 months budget)")


# ============================================================================
# 6. MULTI-SHEET EXCEL (for advanced practice)
# ============================================================================

with pd.ExcelWriter(f'{output_folder}/06_complete_business_data.xlsx', engine='openpyxl') as writer:
    sales_df.head(200).to_excel(writer, sheet_name='Sales', index=False)
    employees_df.to_excel(writer, sheet_name='Employees', index=False)
    products_df.to_excel(writer, sheet_name='Products', index=False)
    customers_df.head(50).to_excel(writer, sheet_name='Customers', index=False)

print("✅ Created: 06_complete_business_data.xlsx (Multi-sheet workbook)")


# ============================================================================
# SUMMARY
# ============================================================================

print("\n" + "="*60)
print("📊 ALL EXCEL FILES CREATED SUCCESSFULLY!")
print("="*60)
print(f"""
Files saved in: {os.path.abspath(output_folder)}

📁 Files Created:
   1. 01_sales_data.xlsx       - 500 sales records
   2. 02_employee_data.xlsx    - 50 employee records
   3. 03_product_inventory.xlsx - 30 products
   4. 04_customer_data.xlsx    - 100 customers
   5. 05_monthly_expenses.xlsx - 12 months budget
   6. 06_complete_business_data.xlsx - Multi-sheet workbook

🎯 Practice Suggestions:
   - Use 01_sales_data.xlsx for Pivot Tables
   - Use 02_employee_data.xlsx for VLOOKUP practice
   - Use 03_product_inventory.xlsx for conditional formatting
   - Use 05_monthly_expenses.xlsx for charts and formulas
   - Use 06_complete_business_data.xlsx for XLOOKUP across sheets
""")
