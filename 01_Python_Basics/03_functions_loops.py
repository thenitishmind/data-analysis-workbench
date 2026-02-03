"""
=============================================================================
📚 PYTHON BASICS - LESSON 3: FUNCTIONS AND LOOPS
=============================================================================
Author: Data Analyst Learning Project
Purpose: Learn control flow and reusable code for Data Analysis

🎯 What you will learn:
   - If/Else conditions
   - For loops
   - While loops
   - Functions (reusable code blocks)
   - Lambda functions
=============================================================================
"""

# ============================================================================
# 🔹 SECTION 1: IF/ELSE CONDITIONS
# ============================================================================
print("=" * 60)
print("🔹 SECTION 1: IF/ELSE CONDITIONS")
print("=" * 60)

# Basic if-else
sales = 15000
target = 10000

if sales >= target:
    print(f"✅ Target achieved! Sales: ₹{sales}")
else:
    print(f"❌ Target not met. Sales: ₹{sales}")

# If-elif-else (multiple conditions)
print("\n--- Sales Performance Grading ---")
performance_score = 85

if performance_score >= 90:
    grade = "Excellent"
elif performance_score >= 75:
    grade = "Good"
elif performance_score >= 60:
    grade = "Average"
else:
    grade = "Needs Improvement"

print(f"Score: {performance_score} → Grade: {grade}")

# Multiple conditions with AND/OR
print("\n--- Loan Eligibility Check ---")
age = 28
income = 50000
credit_score = 720

if age >= 21 and income >= 30000 and credit_score >= 700:
    print("✅ Eligible for loan")
else:
    print("❌ Not eligible for loan")

# Ternary operator (one-line if-else)
status = "High" if sales > 10000 else "Low"
print(f"\nSales status: {status}")


# ============================================================================
# 🔹 SECTION 2: FOR LOOPS
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 2: FOR LOOPS")
print("=" * 60)

# Loop through a list
products = ["Laptop", "Phone", "Tablet", "Watch"]
print("Products in stock:")
for product in products:
    print(f"  - {product}")

# Loop with index using enumerate()
print("\nProducts with index:")
for index, product in enumerate(products, start=1):
    print(f"  {index}. {product}")

# Loop through numbers (range)
print("\nNumbers 1 to 5:")
for i in range(1, 6):
    print(f"  {i}", end=" ")
print()  # New line

# Loop through dictionary
print("\nEmployee details:")
employee = {"name": "Nitish", "role": "Analyst", "experience": 2}
for key, value in employee.items():
    print(f"  {key}: {value}")

# Nested loops (loop inside loop)
print("\nMultiplication table (1-3):")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"  {i} x {j} = {i*j}")
    print()

# Loop with break and continue
print("Finding first sale above 1500:")
sales_data = [800, 1200, 1600, 900, 2000]
for sale in sales_data:
    if sale > 1500:
        print(f"  Found: ₹{sale}")
        break  # Exit loop


# ============================================================================
# 🔹 SECTION 3: WHILE LOOPS
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 3: WHILE LOOPS")
print("=" * 60)

# Basic while loop
count = 1
print("Counting with while:")
while count <= 5:
    print(f"  Count: {count}")
    count += 1

# Real use case: Keep trying until success
print("\nSimulating data fetch attempts:")
attempts = 0
max_attempts = 3
success = False

while attempts < max_attempts and not success:
    attempts += 1
    print(f"  Attempt {attempts}...")
    if attempts == 3:  # Simulate success on 3rd try
        success = True
        print("  ✅ Data fetched successfully!")


# ============================================================================
# 🔹 SECTION 4: FUNCTIONS
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 4: FUNCTIONS")
print("=" * 60)

# Basic function
def greet(name):
    """Simple greeting function"""
    return f"Hello, {name}! Welcome to Data Analysis."

print(greet("Nitish"))

# Function with multiple parameters
def calculate_salary(basic, hra_percent=40, da_percent=20):
    """
    Calculate total salary with HRA and DA
    Default: HRA=40%, DA=20%
    """
    hra = basic * (hra_percent / 100)
    da = basic * (da_percent / 100)
    total = basic + hra + da
    return total

print(f"\nSalary calculation:")
print(f"  Total (Basic 50000): ₹{calculate_salary(50000)}")
print(f"  Total (Basic 50000, HRA 50%): ₹{calculate_salary(50000, hra_percent=50)}")

# Function returning multiple values
def analyze_sales(sales_list):
    """Analyze sales data and return statistics"""
    total = sum(sales_list)
    average = total / len(sales_list)
    maximum = max(sales_list)
    minimum = min(sales_list)
    return total, average, maximum, minimum

sales = [12000, 15000, 8000, 22000, 18000]
total, avg, max_sale, min_sale = analyze_sales(sales)

print(f"\n📊 Sales Analysis:")
print(f"  Total: ₹{total}")
print(f"  Average: ₹{avg:.2f}")
print(f"  Highest: ₹{max_sale}")
print(f"  Lowest: ₹{min_sale}")

# Function with *args (variable number of arguments)
def sum_all(*numbers):
    """Sum any number of values"""
    return sum(numbers)

print(f"\nSum of 1,2,3: {sum_all(1, 2, 3)}")
print(f"Sum of 1,2,3,4,5: {sum_all(1, 2, 3, 4, 5)}")

# Function with **kwargs (keyword arguments)
def create_report(**data):
    """Create a report from any key-value pairs"""
    print("\n📋 Report:")
    for key, value in data.items():
        print(f"  {key}: {value}")

create_report(title="Sales Report", month="December", total=150000)


# ============================================================================
# 🔹 SECTION 5: LAMBDA FUNCTIONS
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 5: LAMBDA FUNCTIONS")
print("=" * 60)

# Lambda = One-line anonymous functions
# Syntax: lambda arguments: expression

# Regular function
def double(x):
    return x * 2

# Same as lambda
double_lambda = lambda x: x * 2

print(f"Double of 5 (function): {double(5)}")
print(f"Double of 5 (lambda): {double_lambda(5)}")

# Lambda with multiple arguments
calculate_area = lambda length, width: length * width
print(f"Area (10 x 5): {calculate_area(10, 5)}")

# Lambda with map() - apply function to each item
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
print(f"\nNumbers: {numbers}")
print(f"Squared: {squared}")

# Lambda with filter() - filter items
sales = [500, 1200, 800, 2500, 900, 3000]
high_sales = list(filter(lambda x: x > 1000, sales))
print(f"\nAll sales: {sales}")
print(f"High sales (>1000): {high_sales}")

# Lambda with sorted() - custom sorting
products = [
    {"name": "Laptop", "price": 50000},
    {"name": "Phone", "price": 20000},
    {"name": "Tablet", "price": 30000}
]
sorted_products = sorted(products, key=lambda x: x["price"])
print(f"\nProducts sorted by price:")
for p in sorted_products:
    print(f"  {p['name']}: ₹{p['price']}")


# ============================================================================
# 🔹 SECTION 6: PRACTICAL EXAMPLE - DATA ANALYSIS FUNCTIONS
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 6: PRACTICAL DATA ANALYSIS FUNCTIONS")
print("=" * 60)

def analyze_monthly_data(data, month_name):
    """
    Complete analysis of monthly data
    Returns a dictionary with all statistics
    """
    analysis = {
        "month": month_name,
        "count": len(data),
        "total": sum(data),
        "average": sum(data) / len(data),
        "maximum": max(data),
        "minimum": min(data),
        "range": max(data) - min(data)
    }
    
    # Categorize each value
    categories = []
    avg = analysis["average"]
    for value in data:
        if value >= avg * 1.2:
            categories.append("High")
        elif value <= avg * 0.8:
            categories.append("Low")
        else:
            categories.append("Normal")
    
    analysis["categories"] = categories
    return analysis

# Use the function
december_sales = [15000, 22000, 18000, 8000, 25000, 12000, 30000]
result = analyze_monthly_data(december_sales, "December")

print(f"\n📊 {result['month']} Sales Analysis")
print(f"  Total Sales: ₹{result['total']:,}")
print(f"  Number of Days: {result['count']}")
print(f"  Average: ₹{result['average']:,.2f}")
print(f"  Highest: ₹{result['maximum']:,}")
print(f"  Lowest: ₹{result['minimum']:,}")
print(f"  Range: ₹{result['range']:,}")
print(f"  Categories: {result['categories']}")


# ============================================================================
# 💡 PRACTICE EXERCISES
# ============================================================================
print("\n" + "=" * 60)
print("💡 PRACTICE EXERCISES")
print("=" * 60)

print("""
Exercise 1: Write a function that:
   - Takes a list of numbers
   - Returns only even numbers
   - Hint: Use % operator and list comprehension

Exercise 2: Create a grading function:
   - Input: list of student scores
   - Output: dictionary with student grades
   - A: 90+, B: 80-89, C: 70-79, D: 60-69, F: <60

Exercise 3: Create a data cleaning function:
   - Input: list of strings (some with extra spaces)
   - Output: cleaned list (stripped, lowercase)
   - Filter out empty strings

Exercise 4: Use lambda with filter to:
   - Filter products priced between 1000-5000
   - From: [500, 1500, 3000, 7000, 2500, 800, 4500]
""")

print("\n✅ Lesson 3 Complete! Move to 04_file_handling.py")
