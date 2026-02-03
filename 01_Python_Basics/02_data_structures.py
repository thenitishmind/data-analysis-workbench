"""
=============================================================================
📚 PYTHON BASICS - LESSON 2: DATA STRUCTURES
=============================================================================
Author: Data Analyst Learning Project
Purpose: Learn Python data structures essential for Data Analysis

🎯 What you will learn:
   - Lists (ordered collections)
   - Tuples (immutable lists)
   - Dictionaries (key-value pairs)
   - Sets (unique values)
=============================================================================
"""

# ============================================================================
# 🔹 SECTION 1: LISTS
# ============================================================================
# Lists are ordered, mutable (changeable) collections
# VERY IMPORTANT for data analysis - you'll use these constantly!

print("=" * 60)
print("🔹 SECTION 1: LISTS")
print("=" * 60)

# Creating lists
sales = [1000, 1500, 1200, 1800, 2000]
products = ["Laptop", "Phone", "Tablet", "Watch"]
mixed_list = [1, "hello", 3.14, True]  # Can mix types

print(f"Sales data: {sales}")
print(f"Products: {products}")
print(f"Mixed list: {mixed_list}")

# Accessing elements (index starts from 0)
print(f"\nFirst sale: {sales[0]}")        # 1000
print(f"Last product: {products[-1]}")     # Watch
print(f"First 3 sales: {sales[0:3]}")      # [1000, 1500, 1200]

# List operations
print("\n--- List Operations ---")
sales.append(2500)          # Add to end
print(f"After append(2500): {sales}")

sales.insert(0, 800)        # Insert at position
print(f"After insert(0, 800): {sales}")

sales.remove(1500)          # Remove specific value
print(f"After remove(1500): {sales}")

popped = sales.pop()        # Remove and return last item
print(f"Popped value: {popped}, List now: {sales}")

# List statistics (useful for analysis!)
print("\n--- List Statistics ---")
numbers = [45, 78, 23, 89, 12, 56, 67]
print(f"Numbers: {numbers}")
print(f"Sum: {sum(numbers)}")
print(f"Max: {max(numbers)}")
print(f"Min: {min(numbers)}")
print(f"Length: {len(numbers)}")
print(f"Average: {sum(numbers) / len(numbers):.2f}")

# Sorting
numbers.sort()
print(f"Sorted (ascending): {numbers}")
numbers.sort(reverse=True)
print(f"Sorted (descending): {numbers}")


# ============================================================================
# 🔹 SECTION 2: LIST COMPREHENSIONS
# ============================================================================
# A powerful way to create lists - used heavily in data analysis!

print("\n" + "=" * 60)
print("🔹 SECTION 2: LIST COMPREHENSIONS")
print("=" * 60)

# Traditional way
squares_traditional = []
for i in range(1, 6):
    squares_traditional.append(i ** 2)
print(f"Squares (traditional): {squares_traditional}")

# List comprehension way (shorter and faster!)
squares = [i ** 2 for i in range(1, 6)]
print(f"Squares (comprehension): {squares}")

# With condition
sales_data = [1000, 500, 1500, 300, 2000, 800]
high_sales = [s for s in sales_data if s > 800]
print(f"\nAll sales: {sales_data}")
print(f"High sales (>800): {high_sales}")

# Transform data
prices = [100, 200, 300, 400]
discounted = [p * 0.9 for p in prices]  # 10% discount
print(f"\nOriginal prices: {prices}")
print(f"After 10% discount: {discounted}")


# ============================================================================
# 🔹 SECTION 3: TUPLES
# ============================================================================
# Tuples are like lists but IMMUTABLE (cannot be changed)
# Use for data that shouldn't change

print("\n" + "=" * 60)
print("🔹 SECTION 3: TUPLES")
print("=" * 60)

# Creating tuples
coordinates = (28.7041, 77.1025)  # Delhi coordinates
months = ("Jan", "Feb", "Mar", "Apr", "May")
single_item = (42,)  # Note the comma for single item tuple

print(f"Coordinates: {coordinates}")
print(f"Months: {months}")

# Accessing elements (same as lists)
print(f"\nLatitude: {coordinates[0]}")
print(f"First 3 months: {months[0:3]}")

# Tuple unpacking (very useful!)
lat, lon = coordinates
print(f"Unpacked - Latitude: {lat}, Longitude: {lon}")

# Multiple assignment
name, age, city = "Nitish", 25, "Delhi"
print(f"Name: {name}, Age: {age}, City: {city}")

# When to use tuples?
# - Coordinates, dates, fixed configurations
# - When data should not be modified
# - Slightly faster than lists


# ============================================================================
# 🔹 SECTION 4: DICTIONARIES
# ============================================================================
# Key-value pairs - like a real dictionary!
# EXTREMELY IMPORTANT for data analysis (similar to JSON data)

print("\n" + "=" * 60)
print("🔹 SECTION 4: DICTIONARIES")
print("=" * 60)

# Creating dictionaries
employee = {
    "name": "Nitish",
    "age": 25,
    "department": "Data Analytics",
    "salary": 50000,
    "skills": ["Python", "SQL", "Excel"]
}

print("Employee Dictionary:")
print(employee)

# Accessing values
print(f"\nName: {employee['name']}")
print(f"Department: {employee['department']}")
print(f"Skills: {employee['skills']}")
print(f"First skill: {employee['skills'][0]}")

# Safe access with get() - returns None if key doesn't exist
print(f"Email: {employee.get('email', 'Not available')}")

# Adding/updating values
employee["email"] = "nitish@company.com"
employee["salary"] = 55000  # Update existing
print(f"\nAfter adding email and updating salary:")
print(employee)

# Dictionary methods
print("\n--- Dictionary Methods ---")
print(f"Keys: {list(employee.keys())}")
print(f"Values: {list(employee.values())}")

# Looping through dictionary
print("\n--- Looping through dictionary ---")
for key, value in employee.items():
    print(f"  {key}: {value}")

# Nested dictionaries (common in real data!)
company = {
    "name": "Tech Corp",
    "departments": {
        "IT": {"employees": 50, "budget": 1000000},
        "HR": {"employees": 10, "budget": 200000},
        "Sales": {"employees": 30, "budget": 500000}
    }
}
print(f"\nIT Budget: ₹{company['departments']['IT']['budget']}")


# ============================================================================
# 🔹 SECTION 5: SETS
# ============================================================================
# Unordered collection of UNIQUE values
# Great for removing duplicates!

print("\n" + "=" * 60)
print("🔹 SECTION 5: SETS")
print("=" * 60)

# Creating sets
fruits = {"apple", "banana", "orange", "apple"}  # Duplicate removed!
print(f"Fruits set: {fruits}")

# From list (removes duplicates)
customer_ids = [101, 102, 101, 103, 102, 104]
unique_customers = set(customer_ids)
print(f"\nOriginal customer IDs: {customer_ids}")
print(f"Unique customers: {unique_customers}")
print(f"Total unique: {len(unique_customers)}")

# Set operations
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

print(f"\nSet A: {set_a}")
print(f"Set B: {set_b}")
print(f"Union (A | B): {set_a | set_b}")           # All elements
print(f"Intersection (A & B): {set_a & set_b}")     # Common elements
print(f"Difference (A - B): {set_a - set_b}")       # In A but not B

# Real use case: Find common customers
store_1_customers = {"John", "Alice", "Bob", "Charlie"}
store_2_customers = {"Alice", "David", "Charlie", "Eve"}
common = store_1_customers & store_2_customers
print(f"\nCustomers in both stores: {common}")


# ============================================================================
# 💡 COMPARISON TABLE
# ============================================================================
print("\n" + "=" * 60)
print("💡 DATA STRUCTURES COMPARISON")
print("=" * 60)

print("""
| Structure  | Ordered | Mutable | Duplicates | Use Case                    |
|------------|---------|---------|------------|-----------------------------|
| List       | ✅ Yes  | ✅ Yes  | ✅ Yes     | General data collection     |
| Tuple      | ✅ Yes  | ❌ No   | ✅ Yes     | Fixed data (coordinates)    |
| Dictionary | ❌ No   | ✅ Yes  | Keys: No   | Key-value mapping (JSON)    |
| Set        | ❌ No   | ✅ Yes  | ❌ No      | Unique values, deduplication|
""")


# ============================================================================
# 💡 PRACTICE EXERCISES
# ============================================================================
print("=" * 60)
print("💡 PRACTICE EXERCISES")
print("=" * 60)

print("""
Exercise 1: Lists
   - Create a list of 10 daily sales figures
   - Find total, average, max, and min sales
   - Create a new list with only sales > average

Exercise 2: Dictionary
   - Create a dictionary for a product with:
     name, price, category, stock, is_available
   - Add a 'discount' key
   - Print all keys and values

Exercise 3: Sets
   - Create two lists of customer emails from different campaigns
   - Find customers who are in both campaigns
   - Find total unique customers across both
""")

print("\n✅ Lesson 2 Complete! Move to 03_functions_loops.py")
