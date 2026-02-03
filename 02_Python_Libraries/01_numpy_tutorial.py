"""
=============================================================================
📚 PYTHON LIBRARIES - LESSON 1: NUMPY
=============================================================================
Author: Data Analyst Learning Project
Purpose: Learn NumPy for numerical computing

🎯 What you will learn:
   - Creating NumPy arrays
   - Array operations
   - Mathematical functions
   - Array manipulation
   - Statistics with NumPy
   
⚠️ INSTALL FIRST: pip install numpy
=============================================================================
"""

import numpy as np

# ============================================================================
# 🔹 SECTION 1: CREATING ARRAYS
# ============================================================================
print("=" * 60)
print("🔹 SECTION 1: CREATING NUMPY ARRAYS")
print("=" * 60)

# From Python list
list_data = [1, 2, 3, 4, 5]
arr = np.array(list_data)
print(f"From list: {arr}")
print(f"Type: {type(arr)}")
print(f"Data type: {arr.dtype}")
print(f"Shape: {arr.shape}")

# 2D Array (Matrix)
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
print(f"\n2D Array (Matrix):\n{matrix}")
print(f"Shape: {matrix.shape}")  # (3, 3) = 3 rows, 3 columns

# Creating arrays with functions
print("\n--- Array Creation Functions ---")
print(f"Zeros: {np.zeros(5)}")
print(f"Ones: {np.ones(5)}")
print(f"Range (0-9): {np.arange(10)}")
print(f"Range (1-10, step 2): {np.arange(1, 11, 2)}")
print(f"Linspace (5 points from 0 to 1): {np.linspace(0, 1, 5)}")
print(f"Random (5 values): {np.random.rand(5)}")
print(f"Random integers (5 values, 1-100): {np.random.randint(1, 100, 5)}")


# ============================================================================
# 🔹 SECTION 2: ARRAY INDEXING AND SLICING
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 2: INDEXING AND SLICING")
print("=" * 60)

arr = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
print(f"Array: {arr}")

# Basic indexing
print(f"\nFirst element (index 0): {arr[0]}")
print(f"Last element (index -1): {arr[-1]}")
print(f"Third element (index 2): {arr[2]}")

# Slicing
print(f"\nFirst 3 elements: {arr[:3]}")
print(f"Last 3 elements: {arr[-3:]}")
print(f"Elements 3 to 7: {arr[2:7]}")
print(f"Every 2nd element: {arr[::2]}")

# 2D Array indexing
matrix = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
])
print(f"\n2D Matrix:\n{matrix}")
print(f"Element at (1,2): {matrix[1, 2]}")  # Row 1, Column 2 = 7
print(f"First row: {matrix[0]}")
print(f"First column: {matrix[:, 0]}")
print(f"Submatrix (2x2):\n{matrix[:2, :2]}")


# ============================================================================
# 🔹 SECTION 3: ARRAY OPERATIONS
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 3: ARRAY OPERATIONS")
print("=" * 60)

a = np.array([1, 2, 3, 4, 5])
b = np.array([10, 20, 30, 40, 50])

print(f"Array a: {a}")
print(f"Array b: {b}")

# Element-wise operations
print(f"\nAddition (a + b): {a + b}")
print(f"Subtraction (b - a): {b - a}")
print(f"Multiplication (a * b): {a * b}")
print(f"Division (b / a): {b / a}")
print(f"Power (a ** 2): {a ** 2}")

# Scalar operations
print(f"\na * 10: {a * 10}")
print(f"a + 100: {a + 100}")

# Comparison (returns boolean array)
print(f"\na > 2: {a > 2}")
print(f"b >= 30: {b >= 30}")

# Boolean filtering (very useful for data analysis!)
sales = np.array([1500, 800, 2200, 950, 3100, 1200])
print(f"\nSales: {sales}")
print(f"Sales > 1000: {sales[sales > 1000]}")
print(f"Sales between 1000-2000: {sales[(sales >= 1000) & (sales <= 2000)]}")


# ============================================================================
# 🔹 SECTION 4: MATHEMATICAL FUNCTIONS
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 4: MATHEMATICAL FUNCTIONS")
print("=" * 60)

numbers = np.array([1, 4, 9, 16, 25])
print(f"Numbers: {numbers}")

print(f"\nSquare root: {np.sqrt(numbers)}")
print(f"Exponential: {np.exp(np.array([1, 2, 3]))}")
print(f"Log: {np.log(np.array([1, 10, 100]))}")
print(f"Absolute: {np.abs(np.array([-5, -3, 0, 3, 5]))}")
print(f"Round: {np.round(np.array([1.2, 2.7, 3.5, 4.9]))}")

# Trigonometry (angles in radians)
angles = np.array([0, np.pi/4, np.pi/2, np.pi])
print(f"\nAngles (radians): {angles}")
print(f"Sine: {np.sin(angles)}")


# ============================================================================
# 🔹 SECTION 5: STATISTICS WITH NUMPY
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 5: STATISTICS (VERY IMPORTANT!)")
print("=" * 60)

# Sample sales data
sales = np.array([15000, 18000, 12000, 22000, 16000, 25000, 14000, 19000])
print(f"Monthly Sales: {sales}")

# Basic statistics
print(f"\n📊 Statistics:")
print(f"  Sum: ₹{np.sum(sales):,}")
print(f"  Mean (Average): ₹{np.mean(sales):,.2f}")
print(f"  Median: ₹{np.median(sales):,.2f}")
print(f"  Standard Deviation: ₹{np.std(sales):,.2f}")
print(f"  Variance: ₹{np.var(sales):,.2f}")
print(f"  Min: ₹{np.min(sales):,}")
print(f"  Max: ₹{np.max(sales):,}")
print(f"  Range: ₹{np.ptp(sales):,}")  # Peak-to-peak (max - min)

# Percentiles
print(f"\n📊 Percentiles:")
print(f"  25th percentile: ₹{np.percentile(sales, 25):,.2f}")
print(f"  50th percentile (Median): ₹{np.percentile(sales, 50):,.2f}")
print(f"  75th percentile: ₹{np.percentile(sales, 75):,.2f}")

# 2D Statistics (along axis)
data = np.array([
    [100, 150, 200],  # Product A: Q1, Q2, Q3
    [120, 180, 160],  # Product B
    [90, 110, 140]    # Product C
])
print(f"\nQuarterly Sales:\n{data}")
print(f"Sum per row (each product): {np.sum(data, axis=1)}")
print(f"Sum per column (each quarter): {np.sum(data, axis=0)}")
print(f"Mean per product: {np.mean(data, axis=1)}")


# ============================================================================
# 🔹 SECTION 6: ARRAY MANIPULATION
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 6: ARRAY MANIPULATION")
print("=" * 60)

# Reshape
arr = np.arange(12)
print(f"Original (1D): {arr}")
reshaped = arr.reshape(3, 4)
print(f"Reshaped (3x4):\n{reshaped}")
reshaped_2 = arr.reshape(4, 3)
print(f"Reshaped (4x3):\n{reshaped_2}")

# Flatten (2D to 1D)
print(f"\nFlattened: {reshaped.flatten()}")

# Transpose
print(f"\nOriginal:\n{reshaped}")
print(f"Transposed:\n{reshaped.T}")

# Concatenate
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(f"\nConcatenate: {np.concatenate([a, b])}")

# Stack
print(f"Vertical stack:\n{np.vstack([a, b])}")
print(f"Horizontal stack: {np.hstack([a, b])}")

# Sort
unsorted = np.array([3, 1, 4, 1, 5, 9, 2, 6])
print(f"\nUnsorted: {unsorted}")
print(f"Sorted: {np.sort(unsorted)}")
print(f"Sort indices: {np.argsort(unsorted)}")


# ============================================================================
# 🔹 SECTION 7: PRACTICAL EXAMPLE
# ============================================================================
print("\n" + "=" * 60)
print("🔹 SECTION 7: PRACTICAL - SALES ANALYSIS")
print("=" * 60)

# Monthly sales data for 4 products over 6 months
np.random.seed(42)  # For reproducibility
sales_data = np.random.randint(10000, 50000, size=(4, 6))
products = ['Laptop', 'Phone', 'Tablet', 'Watch']
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']

print("📊 Sales Data (4 products × 6 months):")
print(f"{'Product':<10}", end="")
for m in months:
    print(f"{m:>10}", end="")
print()
print("-" * 70)

for i, product in enumerate(products):
    print(f"{product:<10}", end="")
    for sale in sales_data[i]:
        print(f"₹{sale:>8,}", end="")
    print()

# Analysis
print("\n📊 Analysis:")
print(f"  Total Revenue: ₹{np.sum(sales_data):,}")
print(f"  Best Selling Product: {products[np.argmax(np.sum(sales_data, axis=1))]}")
print(f"  Worst Selling Product: {products[np.argmin(np.sum(sales_data, axis=1))]}")
print(f"  Best Month: {months[np.argmax(np.sum(sales_data, axis=0))]}")
print(f"  Average Monthly Sale: ₹{np.mean(sales_data):,.2f}")

# Product-wise totals
print("\n📊 Product-wise Total:")
for i, product in enumerate(products):
    total = np.sum(sales_data[i])
    print(f"  {product}: ₹{total:,}")

# Month-wise totals
print("\n📊 Month-wise Total:")
for i, month in enumerate(months):
    total = np.sum(sales_data[:, i])
    print(f"  {month}: ₹{total:,}")


# ============================================================================
# 💡 PRACTICE EXERCISES
# ============================================================================
print("\n" + "=" * 60)
print("💡 PRACTICE EXERCISES")
print("=" * 60)

print("""
Exercise 1: Create an array of 20 random exam scores (50-100)
   - Find mean, median, and standard deviation
   - Find how many students scored above average
   - Find the top 3 scores

Exercise 2: Create a 5x5 matrix of random values
   - Find the sum of each row
   - Find the max of each column
   - Find the overall mean

Exercise 3: Sales Analysis
   - Create weekly sales for 4 weeks (7 days each)
   - Find the best and worst selling day
   - Calculate week-over-week growth percentage
""")

print("\n✅ NumPy Lesson Complete! Move to 02_pandas_tutorial.py")
