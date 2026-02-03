"""
=============================================================================
📚 PYTHON BASICS - LESSON 4: FILE HANDLING
=============================================================================
Author: Data Analyst Learning Project
Purpose: Learn to read and write files (essential for data analysis!)

🎯 What you will learn:
   - Reading text files
   - Writing text files
   - Working with CSV files
   - Working with JSON files
   - Exception handling
=============================================================================
"""

import os
import csv
import json

# Get the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# ============================================================================
# 🔹 SECTION 1: WRITING TEXT FILES
# ============================================================================
print("=" * 60)
print("🔹 SECTION 1: WRITING TEXT FILES")
print("=" * 60)

# Create a sample text file
file_path = os.path.join(SCRIPT_DIR, "sample_output.txt")

# Method 1: Using 'with' statement (recommended - auto-closes file)
with open(file_path, 'w') as file:
    file.write("Welcome to Data Analysis!\n")
    file.write("This is line 2\n")
    file.write("This is line 3\n")

print(f"✅ Created file: {file_path}")

# Writing multiple lines at once
lines = [
    "Sales Report\n",
    "============\n",
    "January: ₹50,000\n",
    "February: ₹45,000\n",
    "March: ₹60,000\n"
]

report_path = os.path.join(SCRIPT_DIR, "sales_report.txt")
with open(report_path, 'w', encoding='utf-8') as file:
    file.writelines(lines)

print(f"✅ Created file: {report_path}")


# ============================================================================
# 🔹 SECTION 2: READING TEXT FILES
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 2: READING TEXT FILES")
print("=" * 60)

# Method 1: Read entire file
print("\n--- Reading entire file ---")
with open(report_path, 'r', encoding='utf-8') as file:
    content = file.read()
    print(content)

# Method 2: Read line by line
print("--- Reading line by line ---")
with open(report_path, 'r', encoding='utf-8') as file:
    for line_number, line in enumerate(file, 1):
        print(f"Line {line_number}: {line.strip()}")

# Method 3: Read all lines into a list
with open(report_path, 'r', encoding='utf-8') as file:
    lines = file.readlines()
    print(f"\nTotal lines in file: {len(lines)}")


# ============================================================================
# 🔹 SECTION 3: WORKING WITH CSV FILES
# ============================================================================
# CSV = Comma Separated Values (most common data format!)
print("\n" + "=" * 60)
print("🔹 SECTION 3: CSV FILES")
print("=" * 60)

# Create sample CSV data
csv_path = os.path.join(SCRIPT_DIR, "employees.csv")

# Writing CSV
print("\n--- Writing CSV file ---")
employees = [
    ["ID", "Name", "Department", "Salary"],
    [1, "Rahul", "IT", 50000],
    [2, "Priya", "HR", 45000],
    [3, "Amit", "Sales", 55000],
    [4, "Sneha", "Marketing", 48000],
    [5, "Vikram", "IT", 52000]
]

with open(csv_path, 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerows(employees)

print(f"✅ Created CSV: {csv_path}")

# Reading CSV - Method 1: Basic
print("\n--- Reading CSV (basic) ---")
with open(csv_path, 'r', encoding='utf-8') as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# Reading CSV - Method 2: As Dictionary (more useful!)
print("\n--- Reading CSV as Dictionary ---")
with open(csv_path, 'r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(f"  {row['Name']} works in {row['Department']}, earns ₹{row['Salary']}")

# Writing CSV from dictionaries
print("\n--- Writing CSV from dictionaries ---")
products_csv = os.path.join(SCRIPT_DIR, "products.csv")

products = [
    {"product_id": 101, "name": "Laptop", "price": 50000, "stock": 25},
    {"product_id": 102, "name": "Phone", "price": 20000, "stock": 100},
    {"product_id": 103, "name": "Tablet", "price": 30000, "stock": 50}
]

with open(products_csv, 'w', newline='', encoding='utf-8') as file:
    fieldnames = ["product_id", "name", "price", "stock"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(products)

print(f"✅ Created CSV: {products_csv}")


# ============================================================================
# 🔹 SECTION 4: WORKING WITH JSON FILES
# ============================================================================
# JSON = JavaScript Object Notation (popular for APIs and config files)
print("\n" + "=" * 60)
print("🔹 SECTION 4: JSON FILES")
print("=" * 60)

# Sample JSON data
company_data = {
    "company": "Tech Solutions Pvt Ltd",
    "founded": 2020,
    "employees": 150,
    "departments": ["IT", "HR", "Sales", "Marketing"],
    "locations": {
        "headquarters": "Mumbai",
        "branches": ["Delhi", "Bangalore", "Pune"]
    },
    "financials": {
        "revenue": 5000000,
        "profit": 1200000,
        "growth_rate": 15.5
    }
}

# Writing JSON
json_path = os.path.join(SCRIPT_DIR, "company.json")

print("\n--- Writing JSON file ---")
with open(json_path, 'w', encoding='utf-8') as file:
    json.dump(company_data, file, indent=4)  # indent makes it readable

print(f"✅ Created JSON: {json_path}")

# Reading JSON
print("\n--- Reading JSON file ---")
with open(json_path, 'r', encoding='utf-8') as file:
    loaded_data = json.load(file)

print(f"Company: {loaded_data['company']}")
print(f"Employees: {loaded_data['employees']}")
print(f"Headquarters: {loaded_data['locations']['headquarters']}")
print(f"Revenue: ₹{loaded_data['financials']['revenue']:,}")

# Converting between JSON string and Python object
print("\n--- JSON String Conversion ---")
json_string = json.dumps(company_data, indent=2)
print(f"JSON String (first 100 chars): {json_string[:100]}...")

# Parse JSON string back to Python
parsed_data = json.loads(json_string)
print(f"Parsed back - Company: {parsed_data['company']}")


# ============================================================================
# 🔹 SECTION 5: EXCEPTION HANDLING
# ============================================================================
# Handle errors gracefully - very important when reading data!
print("\n" + "=" * 60)
print("🔹 SECTION 5: EXCEPTION HANDLING")
print("=" * 60)

# Basic try-except
print("\n--- Handling file not found ---")
try:
    with open("non_existent_file.txt", 'r') as file:
        content = file.read()
except FileNotFoundError:
    print("⚠️ Error: File not found!")
except Exception as e:
    print(f"⚠️ Unexpected error: {e}")

# Multiple exceptions
print("\n--- Handling multiple errors ---")
def safe_divide(a, b):
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        print("⚠️ Cannot divide by zero!")
        return None
    except TypeError:
        print("⚠️ Invalid input types!")
        return None

print(f"10 / 2 = {safe_divide(10, 2)}")
print(f"10 / 0 = {safe_divide(10, 0)}")

# Try-except-else-finally
print("\n--- Complete exception handling ---")
def read_sales_file(filepath):
    try:
        with open(filepath, 'r') as file:
            data = file.read()
    except FileNotFoundError:
        print(f"⚠️ File not found: {filepath}")
        return None
    except PermissionError:
        print(f"⚠️ Permission denied: {filepath}")
        return None
    else:
        # Runs if no exception occurred
        print(f"✅ Successfully read file")
        return data
    finally:
        # Always runs (cleanup code)
        print("📋 File operation completed")

result = read_sales_file(report_path)


# ============================================================================
# 🔹 SECTION 6: PRACTICAL EXAMPLE - DATA PROCESSING
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 6: PRACTICAL DATA PROCESSING")
print("=" * 60)

def process_sales_data(input_csv, output_json):
    """
    Read sales from CSV, analyze, and save results to JSON
    """
    try:
        # Read CSV
        sales_records = []
        with open(input_csv, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                sales_records.append({
                    "id": int(row["ID"]),
                    "name": row["Name"],
                    "department": row["Department"],
                    "salary": int(row["Salary"])
                })
        
        # Analyze data
        total_salary = sum(emp["salary"] for emp in sales_records)
        avg_salary = total_salary / len(sales_records)
        
        # Group by department
        dept_totals = {}
        for emp in sales_records:
            dept = emp["department"]
            if dept not in dept_totals:
                dept_totals[dept] = 0
            dept_totals[dept] += emp["salary"]
        
        # Create summary
        summary = {
            "total_employees": len(sales_records),
            "total_salary": total_salary,
            "average_salary": round(avg_salary, 2),
            "department_totals": dept_totals,
            "employees": sales_records
        }
        
        # Write to JSON
        with open(output_json, 'w', encoding='utf-8') as file:
            json.dump(summary, file, indent=4)
        
        print(f"✅ Processed {len(sales_records)} records")
        print(f"✅ Output saved to: {output_json}")
        return summary
        
    except Exception as e:
        print(f"❌ Error processing data: {e}")
        return None

# Run the processing
summary_path = os.path.join(SCRIPT_DIR, "employee_summary.json")
summary = process_sales_data(csv_path, summary_path)

if summary:
    print(f"\n📊 Summary:")
    print(f"  Total Employees: {summary['total_employees']}")
    print(f"  Total Salary: ₹{summary['total_salary']:,}")
    print(f"  Average Salary: ₹{summary['average_salary']:,}")
    print(f"  Department Totals: {summary['department_totals']}")


# ============================================================================
# 💡 PRACTICE EXERCISES
# ============================================================================
print("\n" + "=" * 60)
print("💡 PRACTICE EXERCISES")
print("=" * 60)

print("""
Exercise 1: Create a function that:
   - Reads a CSV file with product data
   - Filters products with stock < 20
   - Saves the low-stock products to a new CSV

Exercise 2: Create a log file function:
   - Takes a message and writes it with timestamp
   - Appends to file (use 'a' mode instead of 'w')
   - Format: [2024-12-18 10:30:00] Message here

Exercise 3: JSON Configuration:
   - Create a config.json with app settings
   - Read the config at startup
   - Allow updating settings and saving back

Exercise 4: Data Backup:
   - Read a CSV file
   - Convert to JSON
   - Save both CSV and JSON versions with date in filename
""")

print("\n✅ Lesson 4 Complete!")
print("🎉 Python Basics Complete! Move to 02_Python_Libraries folder!")
