"""
=============================================================================
📊 SQL PRACTICE DATABASE SETUP
=============================================================================
Run this file to create a practice SQLite database with sample data.
No installation needed - SQLite is built into Python!
=============================================================================
"""

import sqlite3
import os

# Create database file
db_path = 'practice_database.db'

# Remove existing database
if os.path.exists(db_path):
    os.remove(db_path)
    print(f"🗑️ Removed existing database")

# Connect to database (creates if not exists)
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print("📊 Creating practice database...")
print("="*60)


# ============================================================================
# CREATE TABLES
# ============================================================================

# Departments Table
cursor.execute('''
CREATE TABLE departments (
    dept_id INTEGER PRIMARY KEY,
    dept_name TEXT NOT NULL,
    location TEXT,
    budget REAL
)
''')

# Employees Table
cursor.execute('''
CREATE TABLE employees (
    emp_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT,
    department TEXT,
    dept_id INTEGER,
    position TEXT,
    salary REAL,
    manager_id INTEGER,
    hire_date TEXT,
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
)
''')

# Customers Table
cursor.execute('''
CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT,
    phone TEXT,
    city TEXT,
    state TEXT,
    registration_date TEXT,
    loyalty_points INTEGER DEFAULT 0
)
''')

# Products Table
cursor.execute('''
CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT,
    price REAL,
    cost REAL,
    stock INTEGER,
    supplier TEXT
)
''')

# Orders Table
cursor.execute('''
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date TEXT,
    status TEXT,
    payment_method TEXT,
    total_amount REAL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)
''')

# Order Items Table
cursor.execute('''
CREATE TABLE order_items (
    item_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    unit_price REAL,
    discount_percent REAL DEFAULT 0,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
)
''')

print("✅ Tables created")


# ============================================================================
# INSERT DATA
# ============================================================================

# Departments
departments = [
    (1, 'Engineering', 'Building A', 500000),
    (2, 'Sales', 'Building B', 350000),
    (3, 'Marketing', 'Building B', 280000),
    (4, 'Human Resources', 'Building A', 200000),
    (5, 'Finance', 'Building C', 320000),
    (6, 'IT Support', 'Building A', 250000)
]
cursor.executemany("INSERT INTO departments VALUES (?,?,?,?)", departments)
print(f"✅ Inserted {len(departments)} departments")

# Employees
employees = [
    (1, 'Rajesh Kumar', 'rajesh.kumar@company.com', 'Engineering', 1, 'Manager', 120000, None, '2020-01-15'),
    (2, 'Priya Sharma', 'priya.sharma@company.com', 'Engineering', 1, 'Senior Developer', 85000, 1, '2020-03-15'),
    (3, 'Amit Patel', 'amit.patel@company.com', 'Engineering', 1, 'Developer', 65000, 1, '2021-06-01'),
    (4, 'Sneha Gupta', 'sneha.gupta@company.com', 'Engineering', 1, 'Junior Developer', 45000, 2, '2022-01-10'),
    (5, 'Vikram Singh', 'vikram.singh@company.com', 'Engineering', 1, 'Developer', 70000, 1, '2020-08-20'),
    (6, 'Neha Reddy', 'neha.reddy@company.com', 'Sales', 2, 'Sales Manager', 110000, None, '2020-02-01'),
    (7, 'Rahul Verma', 'rahul.verma@company.com', 'Sales', 2, 'Sales Executive', 55000, 6, '2021-03-15'),
    (8, 'Anita Desai', 'anita.desai@company.com', 'Sales', 2, 'Sales Executive', 52000, 6, '2021-07-20'),
    (9, 'Karthik Nair', 'karthik.nair@company.com', 'Sales', 2, 'Senior Sales', 75000, 6, '2020-05-10'),
    (10, 'Meera Iyer', 'meera.iyer@company.com', 'Marketing', 3, 'Marketing Manager', 95000, None, '2020-02-15'),
    (11, 'Arjun Menon', 'arjun.menon@company.com', 'Marketing', 3, 'Content Writer', 48000, 10, '2021-09-01'),
    (12, 'Divya Pillai', 'divya.pillai@company.com', 'Marketing', 3, 'Social Media', 50000, 10, '2022-02-14'),
    (13, 'Sunita Rao', 'sunita.rao@company.com', 'Human Resources', 4, 'HR Manager', 90000, None, '2020-01-25'),
    (14, 'Deepak Joshi', 'deepak.joshi@company.com', 'Human Resources', 4, 'HR Executive', 45000, 13, '2021-11-10'),
    (15, 'Lakshmi K', 'lakshmi.k@company.com', 'Finance', 5, 'Finance Manager', 105000, None, '2020-03-10'),
    (16, 'Ravi Shankar', 'ravi.shankar@company.com', 'Finance', 5, 'Accountant', 55000, 15, '2021-04-20'),
    (17, 'Pooja Mehta', 'pooja.mehta@company.com', 'Finance', 5, 'Financial Analyst', 65000, 15, '2020-07-15'),
    (18, 'Sanjay Kapoor', 'sanjay.kapoor@company.com', 'IT Support', 6, 'IT Manager', 85000, None, '2020-04-15'),
    (19, 'Kavitha S', 'kavitha.s@company.com', 'IT Support', 6, 'System Admin', 60000, 18, '2021-08-01'),
    (20, 'Mohan Das', 'mohan.das@company.com', 'IT Support', 6, 'Help Desk', 40000, 18, '2022-03-20')
]
cursor.executemany("INSERT INTO employees VALUES (?,?,?,?,?,?,?,?,?)", employees)
print(f"✅ Inserted {len(employees)} employees")

# Customers
customers = [
    (1, 'Arun Sharma', 'arun@email.com', '9898989801', 'Mumbai', 'Maharashtra', '2023-01-15', 1500),
    (2, 'Bhavna Patel', 'bhavna@email.com', '9898989802', 'Ahmedabad', 'Gujarat', '2023-01-20', 2200),
    (3, 'Chetan Kumar', 'chetan@email.com', '9898989803', 'Bangalore', 'Karnataka', '2023-02-01', 800),
    (4, 'Deepa Nair', 'deepa@email.com', '9898989804', 'Chennai', 'Tamil Nadu', '2023-02-10', 3500),
    (5, 'Eshan Gupta', 'eshan@email.com', '9898989805', 'Delhi', 'Delhi', '2023-02-15', 1200),
    (6, 'Fatima Khan', 'fatima@email.com', '9898989806', 'Hyderabad', 'Telangana', '2023-03-01', 900),
    (7, 'Gaurav Singh', 'gaurav@email.com', '9898989807', 'Pune', 'Maharashtra', '2023-03-10', 2800),
    (8, 'Hema Reddy', 'hema@email.com', '9898989808', 'Bangalore', 'Karnataka', '2023-03-15', 1600),
    (9, 'Irfan Ahmed', 'irfan@email.com', '9898989809', 'Mumbai', 'Maharashtra', '2023-03-20', 500),
    (10, 'Jaya Krishnan', 'jaya@email.com', '9898989810', 'Kochi', 'Kerala', '2023-04-01', 4200),
    (11, 'Kartik Mehta', 'kartik@email.com', '9898989811', 'Jaipur', 'Rajasthan', '2023-04-10', 0),
    (12, 'Lata Deshmukh', 'lata@email.com', '9898989812', 'Nagpur', 'Maharashtra', '2023-04-15', 1100)
]
cursor.executemany("INSERT INTO customers VALUES (?,?,?,?,?,?,?,?)", customers)
print(f"✅ Inserted {len(customers)} customers")

# Products
products = [
    (1, 'Laptop Pro 15', 'Electronics', 75000, 60000, 50, 'TechCorp'),
    (2, 'Wireless Mouse', 'Electronics', 1500, 800, 200, 'TechCorp'),
    (3, 'Bluetooth Headphones', 'Electronics', 3500, 2000, 150, 'AudioMax'),
    (4, 'USB-C Hub', 'Electronics', 2500, 1500, 100, 'TechCorp'),
    (5, 'Mechanical Keyboard', 'Electronics', 5000, 3000, 75, 'KeyMaster'),
    (6, 'Cotton T-Shirt', 'Clothing', 599, 250, 500, 'FashionHub'),
    (7, 'Denim Jeans', 'Clothing', 1999, 1000, 200, 'FashionHub'),
    (8, 'Winter Jacket', 'Clothing', 3999, 2500, 80, 'WarmWear'),
    (9, 'Running Shoes', 'Clothing', 4500, 2800, 120, 'SportyFit'),
    (10, 'Python Programming', 'Books', 650, 400, 100, 'BookWorld'),
    (11, 'Data Science Handbook', 'Books', 850, 500, 80, 'BookWorld'),
    (12, 'SQL for Beginners', 'Books', 450, 250, 150, 'BookWorld'),
    (13, 'Coffee Maker', 'Home', 4500, 3000, 40, 'HomeApply'),
    (14, 'Air Fryer', 'Home', 6500, 4500, 30, 'HomeApply'),
    (15, 'Yoga Mat', 'Sports', 1200, 600, 100, 'FitGear'),
    (16, 'Dumbbells Set', 'Sports', 3500, 2200, 50, 'FitGear')
]
cursor.executemany("INSERT INTO products VALUES (?,?,?,?,?,?,?)", products)
print(f"✅ Inserted {len(products)} products")

# Orders
orders = [
    (1001, 1, '2024-01-05', 'Delivered', 'Credit Card', 78500),
    (1002, 2, '2024-01-08', 'Delivered', 'UPI', 5500),
    (1003, 3, '2024-01-10', 'Delivered', 'Debit Card', 12500),
    (1004, 4, '2024-01-15', 'Delivered', 'Net Banking', 8999),
    (1005, 5, '2024-01-18', 'Shipped', 'UPI', 2400),
    (1006, 1, '2024-01-20', 'Delivered', 'Credit Card', 4500),
    (1007, 6, '2024-01-25', 'Delivered', 'COD', 3500),
    (1008, 7, '2024-01-28', 'Processing', 'Credit Card', 15000),
    (1009, 2, '2024-02-01', 'Delivered', 'UPI', 6800),
    (1010, 8, '2024-02-05', 'Delivered', 'Debit Card', 4200),
    (1011, 4, '2024-02-08', 'Shipped', 'Net Banking', 9500),
    (1012, 9, '2024-02-10', 'Cancelled', 'UPI', 2500),
    (1013, 10, '2024-02-15', 'Delivered', 'Credit Card', 82000),
    (1014, 3, '2024-02-18', 'Delivered', 'UPI', 3200),
    (1015, 5, '2024-02-20', 'Processing', 'COD', 7500)
]
cursor.executemany("INSERT INTO orders VALUES (?,?,?,?,?,?)", orders)
print(f"✅ Inserted {len(orders)} orders")

# Order Items
order_items = [
    (1, 1001, 1, 1, 75000, 0),
    (2, 1001, 2, 1, 1500, 0),
    (3, 1001, 4, 1, 2000, 20),
    (4, 1002, 3, 1, 3500, 0),
    (5, 1002, 15, 1, 1000, 16.67),
    (6, 1003, 5, 1, 5000, 0),
    (7, 1003, 14, 1, 6500, 0),
    (8, 1003, 12, 2, 450, 0),
    (9, 1004, 7, 2, 1999, 0),
    (10, 1004, 6, 5, 599, 0),
    (11, 1005, 10, 2, 650, 0),
    (12, 1005, 11, 1, 850, 0),
    (13, 1006, 13, 1, 4500, 0),
    (14, 1007, 3, 1, 3500, 0),
    (15, 1008, 9, 2, 4500, 0),
    (16, 1008, 16, 1, 3500, 0),
    (17, 1008, 15, 2, 1200, 0),
    (18, 1009, 4, 2, 2500, 0),
    (19, 1009, 2, 1, 1500, 0),
    (20, 1010, 8, 1, 3999, 0),
    (21, 1011, 5, 1, 5000, 0),
    (22, 1011, 2, 3, 1500, 0),
    (23, 1012, 4, 1, 2500, 0),
    (24, 1013, 1, 1, 75000, 0),
    (25, 1013, 5, 1, 5000, 0),
    (26, 1014, 16, 1, 3200, 0),
    (27, 1015, 14, 1, 6500, 0),
    (28, 1015, 15, 1, 1000, 0)
]
cursor.executemany("INSERT INTO order_items VALUES (?,?,?,?,?,?)", order_items)
print(f"✅ Inserted {len(order_items)} order items")

conn.commit()


# ============================================================================
# VERIFY DATABASE
# ============================================================================

print("\n" + "="*60)
print("📊 DATABASE SUMMARY")
print("="*60)

cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
tables = cursor.fetchall()

for table in tables:
    table_name = table[0]
    cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
    count = cursor.fetchone()[0]
    print(f"   📁 {table_name}: {count} records")


# ============================================================================
# SAMPLE QUERIES
# ============================================================================

print("\n" + "="*60)
print("📝 SAMPLE QUERIES TO TRY")
print("="*60)

sample_queries = """

-- 1. Basic SELECT
SELECT * FROM employees;

-- 2. Filter with WHERE
SELECT name, salary FROM employees WHERE salary > 70000;

-- 3. ORDER BY
SELECT name, salary FROM employees ORDER BY salary DESC;

-- 4. COUNT and GROUP BY
SELECT department, COUNT(*) as count, AVG(salary) as avg_salary
FROM employees
GROUP BY department;

-- 5. JOIN tables
SELECT e.name, e.salary, d.dept_name, d.budget
FROM employees e
JOIN departments d ON e.dept_id = d.dept_id;

-- 6. Subquery
SELECT name, salary FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);

-- 7. Top selling products
SELECT p.product_name, SUM(oi.quantity) as total_sold
FROM products p
JOIN order_items oi ON p.product_id = oi.product_id
GROUP BY p.product_id
ORDER BY total_sold DESC
LIMIT 5;

-- 8. Customer order summary
SELECT c.name, COUNT(o.order_id) as orders, SUM(o.total_amount) as total_spent
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id
ORDER BY total_spent DESC;

"""
print(sample_queries)


# ============================================================================
# CLOSE CONNECTION
# ============================================================================

conn.close()

print("="*60)
print(f"✅ Database created successfully: {os.path.abspath(db_path)}")
print("="*60)
print("""
🎯 How to use this database:

1. With Python:
   import sqlite3
   conn = sqlite3.connect('practice_database.db')
   
2. With DB Browser for SQLite:
   - Download from: https://sqlitebrowser.org/
   - Open the .db file

3. With VS Code SQLite Extension:
   - Install "SQLite" extension
   - Right-click on .db file → Open Database
""")
