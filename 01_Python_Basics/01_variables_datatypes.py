"""
=============================================================================
📚 PYTHON BASICS - LESSON 1: VARIABLES AND DATA TYPES
=============================================================================
Author: Data Analyst Learning Project
Purpose: Learn Python fundamentals for Data Analysis

🎯 What you will learn:
   - Variables (storing data)
   - Data Types (numbers, text, true/false)
   - Type conversion
   - Basic operations
=============================================================================
"""

# ============================================================================
# 🔹 SECTION 1: VARIABLES
# ============================================================================
# Variables are like containers that store data
# You can name them anything (but no spaces, and can't start with numbers)

# Creating variables (no need to declare type - Python figures it out!)
name = "Nitish"          # This is a STRING (text)
age = 25                 # This is an INTEGER (whole number)
salary = 50000.50        # This is a FLOAT (decimal number)
is_employed = True       # This is a BOOLEAN (True or False)

# Printing variables
print("=" * 50)
print("🔹 SECTION 1: VARIABLES")
print("=" * 50)
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Salary: ₹{salary}")
print(f"Is Employed: {is_employed}")


# ============================================================================
# 🔹 SECTION 2: DATA TYPES
# ============================================================================
print("\n" + "=" * 50)
print("🔹 SECTION 2: DATA TYPES")
print("=" * 50)

# 1. STRING (str) - Text data
company_name = "Tech Solutions Pvt Ltd"
city = 'Mumbai'  # Single or double quotes both work
print(f"Company: {company_name} (Type: {type(company_name)})")

# 2. INTEGER (int) - Whole numbers
employees_count = 150
products_sold = 10000
print(f"Employees: {employees_count} (Type: {type(employees_count)})")

# 3. FLOAT (float) - Decimal numbers
revenue = 5000000.75
growth_rate = 15.5
print(f"Revenue: ₹{revenue} (Type: {type(revenue)})")

# 4. BOOLEAN (bool) - True or False
is_profitable = True
has_losses = False
print(f"Is Profitable: {is_profitable} (Type: {type(is_profitable)})")

# 5. NONE (NoneType) - No value / Empty
middle_name = None
print(f"Middle Name: {middle_name} (Type: {type(middle_name)})")


# ============================================================================
# 🔹 SECTION 3: STRING OPERATIONS (Very important for data cleaning!)
# ============================================================================
print("\n" + "=" * 50)
print("🔹 SECTION 3: STRING OPERATIONS")
print("=" * 50)

text = "  Hello, I am learning Data Analysis!  "

# Common string methods
print(f"Original: '{text}'")
print(f"Uppercase: '{text.upper()}'")           # CONVERT TO UPPERCASE
print(f"Lowercase: '{text.lower()}'")           # convert to lowercase
print(f"Stripped: '{text.strip()}'")            # Remove extra spaces
print(f"Replace: '{text.replace('Data', 'Python')}'")  # Replace text
print(f"Split: {text.split()}")                 # Split into list of words
print(f"Length: {len(text)}")                   # Count characters

# String slicing (extracting parts)
sample = "Data Analyst"
print(f"\nString: '{sample}'")
print(f"First 4 chars: '{sample[0:4]}'")        # Data
print(f"Last 7 chars: '{sample[-7:]}'")         # Analyst
print(f"First char: '{sample[0]}'")             # D


# ============================================================================
# 🔹 SECTION 4: NUMERIC OPERATIONS
# ============================================================================
print("\n" + "=" * 50)
print("🔹 SECTION 4: NUMERIC OPERATIONS")
print("=" * 50)

# Basic arithmetic
a = 100
b = 30

print(f"a = {a}, b = {b}")
print(f"Addition: a + b = {a + b}")           # 130
print(f"Subtraction: a - b = {a - b}")        # 70
print(f"Multiplication: a * b = {a * b}")     # 3000
print(f"Division: a / b = {a / b:.2f}")       # 3.33 (float result)
print(f"Floor Division: a // b = {a // b}")   # 3 (whole number only)
print(f"Modulus: a % b = {a % b}")            # 10 (remainder)
print(f"Power: a ** 2 = {a ** 2}")            # 10000 (a squared)

# Useful for Data Analysis
import math
numbers = [10, 20, 30, 40, 50]
print(f"\nNumbers: {numbers}")
print(f"Sum: {sum(numbers)}")
print(f"Max: {max(numbers)}")
print(f"Min: {min(numbers)}")
print(f"Average: {sum(numbers) / len(numbers)}")


# ============================================================================
# 🔹 SECTION 5: TYPE CONVERSION
# ============================================================================
print("\n" + "=" * 50)
print("🔹 SECTION 5: TYPE CONVERSION")
print("=" * 50)

# Converting between types (very common in data analysis!)

# String to Integer
str_number = "100"
int_number = int(str_number)
print(f"String '100' to Integer: {int_number} (Type: {type(int_number)})")

# String to Float
str_decimal = "99.99"
float_number = float(str_decimal)
print(f"String '99.99' to Float: {float_number} (Type: {type(float_number)})")

# Number to String
price = 999
str_price = str(price)
print(f"Integer 999 to String: '{str_price}' (Type: {type(str_price)})")

# Float to Integer (removes decimal part)
decimal = 15.7
whole = int(decimal)
print(f"Float 15.7 to Integer: {whole}")


# ============================================================================
# 🔹 SECTION 6: USER INPUT
# ============================================================================
print("\n" + "=" * 50)
print("🔹 SECTION 6: USER INPUT EXAMPLE")
print("=" * 50)

# Uncomment the lines below to try user input:
# user_name = input("Enter your name: ")
# user_age = int(input("Enter your age: "))
# print(f"Hello {user_name}! You will be {user_age + 1} next year.")

print("(Uncomment the input lines in the code to try user input)")


# ============================================================================
# 💡 PRACTICE EXERCISES
# ============================================================================
print("\n" + "=" * 50)
print("💡 PRACTICE EXERCISES - TRY THESE!")
print("=" * 50)

print("""
Exercise 1: Create variables for a product
   - product_name (string)
   - price (float)
   - quantity (integer)
   - is_available (boolean)
   - Calculate total_value = price * quantity

Exercise 2: String manipulation
   - Create a string with your full name
   - Print it in uppercase
   - Print the first 3 characters
   - Count the total characters

Exercise 3: Calculate
   - Monthly salary = 50000
   - Calculate annual salary
   - Calculate daily salary (assume 30 days/month)
   - Print all values formatted nicely
""")

print("\n✅ Lesson 1 Complete! Move to 02_data_structures.py")
