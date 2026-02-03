# 🗄️ SQL Installation Guide for Data Analysis

## Complete Database Setup for Windows

---

## 📋 Table of Contents

1. [Which Database to Choose?](#1-which-database-to-choose)
2. [SQLite Installation (Easiest)](#2-sqlite-installation)
3. [MySQL Installation](#3-mysql-installation)
4. [PostgreSQL Installation](#4-postgresql-installation)
5. [SQL Tools & Editors](#5-sql-tools--editors)
6. [Connect Python to SQL](#6-connect-python-to-sql)
7. [Practice Database Setup](#7-practice-database-setup)

---

## 1. Which Database to Choose?

### Comparison Table

| Feature | SQLite | MySQL | PostgreSQL |
|---------|--------|-------|------------|
| **Difficulty** | ⭐ Easy | ⭐⭐ Medium | ⭐⭐⭐ Advanced |
| **Installation** | No install needed | Requires setup | Requires setup |
| **Best For** | Learning, Small projects | Web apps, Medium data | Large data, Analytics |
| **Speed** | Fast for small data | Very fast | Excellent for complex queries |
| **Cost** | Free | Free | Free |

### 🎯 Recommendation for Beginners

**Start with SQLite** because:
- Already included in Python (no installation!)
- Single file database (easy to backup)
- Perfect for learning SQL syntax
- Great for data analysis projects

---

## 2. SQLite Installation

### Good News: Already Installed! 🎉

SQLite comes built into Python. No separate installation needed.

### Verify SQLite in Python
```cmd
python -c "import sqlite3; print('SQLite version:', sqlite3.sqlite_version)"
```

### Using SQLite with Python
```python
import sqlite3

# Create/Connect to database (creates file if not exists)
conn = sqlite3.connect('my_database.db')
cursor = conn.cursor()

# Create table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        age INTEGER,
        grade REAL
    )
''')

# Insert data
cursor.execute("INSERT INTO students (name, age, grade) VALUES ('Rahul', 20, 85.5)")
conn.commit()

# Query data
cursor.execute("SELECT * FROM students")
print(cursor.fetchall())

conn.close()
```

### SQLite Browser (GUI Tool)

**Download DB Browser for SQLite:**
```
https://sqlitebrowser.org/dl/
```

**Installation:**
1. Download Windows installer
2. Run and follow prompts
3. Open your `.db` files with this tool

---

## 3. MySQL Installation

### Step 1: Download MySQL

**Go to:**
```
https://dev.mysql.com/downloads/installer/
```

- Click "MySQL Installer for Windows"
- Choose "mysql-installer-community-x.x.x.msi"
- Click "No thanks, just start my download"

### Step 2: Run Installer

1. Double-click the downloaded file
2. Choose **"Developer Default"** or **"Server only"**
3. Click "Next" and "Execute" to download components

### Step 3: Configuration

**Server Configuration:**
- Config Type: Development Computer
- Port: 3306 (default)
- Click Next

**Authentication:**
- Choose "Use Strong Password Encryption"
- Set root password: (Remember this!)
  ```
  Example: MyPassword123!
  ```

**Windows Service:**
- ☑ Configure MySQL Server as a Windows Service
- Service Name: MySQL80
- ☑ Start the MySQL Server at System Startup

### Step 4: Complete Installation
- Click "Execute" to apply configuration
- Click "Finish"

### Step 5: Add MySQL to PATH

1. Search "Environment Variables" in Windows
2. Click "Environment Variables"
3. Under "System variables", find "Path"
4. Click "Edit" → "New"
5. Add: `C:\Program Files\MySQL\MySQL Server 8.0\bin`
6. Click OK on all windows

### Step 6: Verify Installation

Open new Command Prompt:
```cmd
mysql --version
```

Login to MySQL:
```cmd
mysql -u root -p
```
Enter your password when prompted.

### Step 7: Install Python MySQL Connector
```cmd
pip install mysql-connector-python
```

### Python + MySQL Example
```python
import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="test_db"
)

cursor = conn.cursor()

# Create database (run once)
cursor.execute("CREATE DATABASE IF NOT EXISTS test_db")

# Create table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS employees (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100),
        salary DECIMAL(10,2)
    )
''')

conn.commit()
conn.close()
```

---

## 4. PostgreSQL Installation

### Step 1: Download PostgreSQL

**Go to:**
```
https://www.postgresql.org/download/windows/
```

- Click "Download the installer"
- Choose latest version for Windows x86-64

### Step 2: Run Installer

1. Run the downloaded file
2. Choose installation directory (default is fine)
3. Select components:
   - ☑ PostgreSQL Server
   - ☑ pgAdmin 4 (GUI tool)
   - ☑ Command Line Tools

### Step 3: Set Password

- Set superuser password (Remember this!)
  ```
  Example: PostgresPass123!
  ```
- Port: 5432 (default)
- Locale: Default

### Step 4: Complete Installation
- Click Next → Next → Finish
- Uncheck "Launch Stack Builder" (optional components)

### Step 5: Verify Installation

**Open pgAdmin 4:**
- Search "pgAdmin" in Windows Start
- Right-click "PostgreSQL" → Connect
- Enter your password

**Command Line:**
```cmd
# Open Command Prompt
psql -U postgres
```
Enter password when prompted.

### Step 6: Install Python PostgreSQL Connector
```cmd
pip install psycopg2-binary
```

### Python + PostgreSQL Example
```python
import psycopg2

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    database="postgres",
    user="postgres",
    password="your_password"
)

cursor = conn.cursor()

# Create table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS products (
        id SERIAL PRIMARY KEY,
        name VARCHAR(100),
        price NUMERIC(10,2)
    )
''')

conn.commit()
conn.close()
```

---

## 5. SQL Tools & Editors

### Free GUI Tools

| Tool | Database Support | Download |
|------|-----------------|----------|
| **DB Browser for SQLite** | SQLite only | sqlitebrowser.org |
| **MySQL Workbench** | MySQL | dev.mysql.com/downloads/workbench/ |
| **pgAdmin** | PostgreSQL | Comes with PostgreSQL |
| **DBeaver** | All databases | dbeaver.io |
| **Azure Data Studio** | All databases | Microsoft free tool |

### 🎯 Recommended: DBeaver (Universal)

**Download:**
```
https://dbeaver.io/download/
```

**Why DBeaver?**
- Works with ALL databases (SQLite, MySQL, PostgreSQL, etc.)
- Free and open-source
- Beautiful interface
- Great for beginners

**Installation:**
1. Download Community Edition
2. Run installer
3. Follow prompts
4. Launch and connect to your database

---

## 6. Connect Python to SQL

### Install All Database Connectors
```cmd
pip install sqlite3
pip install mysql-connector-python
pip install psycopg2-binary
pip install sqlalchemy
```

### SQLAlchemy (Universal Connector)

SQLAlchemy works with all databases using the same code!

```python
from sqlalchemy import create_engine
import pandas as pd

# SQLite
engine = create_engine('sqlite:///my_database.db')

# MySQL
# engine = create_engine('mysql+mysqlconnector://user:password@localhost/dbname')

# PostgreSQL
# engine = create_engine('postgresql://user:password@localhost/dbname')

# Read SQL query into DataFrame
df = pd.read_sql("SELECT * FROM employees", engine)
print(df)

# Write DataFrame to SQL
df.to_sql('new_table', engine, if_exists='replace', index=False)
```

### Pandas + SQL (Recommended Method)

```python
import pandas as pd
import sqlite3

# Create connection
conn = sqlite3.connect('sales.db')

# Read CSV and save to SQL
df = pd.read_csv('sales_data.csv')
df.to_sql('sales', conn, if_exists='replace', index=False)

# Query with SQL
result = pd.read_sql_query("""
    SELECT category, SUM(amount) as total
    FROM sales
    GROUP BY category
    ORDER BY total DESC
""", conn)

print(result)
conn.close()
```

---

## 7. Practice Database Setup

### Create Practice Database with Python

Save this as `setup_practice_db.py`:

```python
"""
Practice Database Setup
Run this to create a sample database for SQL practice
"""

import sqlite3
import random
from datetime import datetime, timedelta

# Create database
conn = sqlite3.connect('practice_database.db')
cursor = conn.cursor()

# Drop existing tables
cursor.execute("DROP TABLE IF EXISTS order_items")
cursor.execute("DROP TABLE IF EXISTS orders")
cursor.execute("DROP TABLE IF EXISTS products")
cursor.execute("DROP TABLE IF EXISTS customers")
cursor.execute("DROP TABLE IF EXISTS employees")
cursor.execute("DROP TABLE IF EXISTS departments")

# Create Departments table
cursor.execute('''
    CREATE TABLE departments (
        dept_id INTEGER PRIMARY KEY,
        dept_name TEXT NOT NULL,
        location TEXT,
        budget REAL
    )
''')

# Create Employees table
cursor.execute('''
    CREATE TABLE employees (
        emp_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        department TEXT,
        dept_id INTEGER,
        salary REAL,
        hire_date TEXT,
        manager_id INTEGER,
        FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
    )
''')

# Create Customers table
cursor.execute('''
    CREATE TABLE customers (
        customer_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT,
        city TEXT,
        registration_date TEXT
    )
''')

# Create Products table
cursor.execute('''
    CREATE TABLE products (
        product_id INTEGER PRIMARY KEY,
        product_name TEXT NOT NULL,
        category TEXT,
        price REAL,
        stock INTEGER
    )
''')

# Create Orders table
cursor.execute('''
    CREATE TABLE orders (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        order_date TEXT,
        total_amount REAL,
        status TEXT,
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
    )
''')

# Create Order Items table
cursor.execute('''
    CREATE TABLE order_items (
        item_id INTEGER PRIMARY KEY,
        order_id INTEGER,
        product_id INTEGER,
        quantity INTEGER,
        unit_price REAL,
        FOREIGN KEY (order_id) REFERENCES orders(order_id),
        FOREIGN KEY (product_id) REFERENCES products(product_id)
    )
''')

# Insert Departments
departments = [
    (1, 'Engineering', 'Building A', 500000),
    (2, 'Sales', 'Building B', 350000),
    (3, 'Marketing', 'Building B', 280000),
    (4, 'HR', 'Building A', 200000),
    (5, 'Finance', 'Building C', 320000)
]
cursor.executemany("INSERT INTO departments VALUES (?,?,?,?)", departments)

# Insert Employees
employees = [
    (1, 'Rajesh Kumar', 'Engineering', 1, 85000, '2020-01-15', None),
    (2, 'Priya Sharma', 'Engineering', 1, 72000, '2020-06-20', 1),
    (3, 'Amit Patel', 'Sales', 2, 65000, '2021-03-10', None),
    (4, 'Sneha Gupta', 'Sales', 2, 55000, '2021-08-15', 3),
    (5, 'Vikram Singh', 'Marketing', 3, 60000, '2020-11-01', None),
    (6, 'Neha Reddy', 'Marketing', 3, 52000, '2022-02-14', 5),
    (7, 'Rahul Verma', 'HR', 4, 58000, '2021-01-20', None),
    (8, 'Anita Desai', 'Finance', 5, 75000, '2020-04-10', None),
    (9, 'Karthik Nair', 'Engineering', 1, 68000, '2022-05-01', 1),
    (10, 'Meera Iyer', 'Sales', 2, 48000, '2023-01-15', 3)
]
cursor.executemany("INSERT INTO employees VALUES (?,?,?,?,?,?,?)", employees)

# Insert Customers
customers = [
    (1, 'Customer A', 'a@email.com', 'Mumbai', '2023-01-10'),
    (2, 'Customer B', 'b@email.com', 'Delhi', '2023-02-15'),
    (3, 'Customer C', 'c@email.com', 'Bangalore', '2023-03-20'),
    (4, 'Customer D', 'd@email.com', 'Chennai', '2023-04-25'),
    (5, 'Customer E', 'e@email.com', 'Hyderabad', '2023-05-30'),
    (6, 'Customer F', 'f@email.com', 'Mumbai', '2023-06-10'),
    (7, 'Customer G', 'g@email.com', 'Delhi', '2023-07-15'),
    (8, 'Customer H', 'h@email.com', 'Pune', '2023-08-20')
]
cursor.executemany("INSERT INTO customers VALUES (?,?,?,?,?)", customers)

# Insert Products
products = [
    (1, 'Laptop', 'Electronics', 55000, 50),
    (2, 'Smartphone', 'Electronics', 25000, 100),
    (3, 'Headphones', 'Electronics', 3500, 200),
    (4, 'T-Shirt', 'Clothing', 800, 500),
    (5, 'Jeans', 'Clothing', 1500, 300),
    (6, 'Jacket', 'Clothing', 3000, 100),
    (7, 'Coffee Maker', 'Home', 4500, 75),
    (8, 'Blender', 'Home', 2500, 120),
    (9, 'Python Book', 'Books', 600, 200),
    (10, 'SQL Guide', 'Books', 450, 150)
]
cursor.executemany("INSERT INTO products VALUES (?,?,?,?,?)", products)

# Insert Orders
orders = [
    (1001, 1, '2024-01-05', 58500, 'Delivered'),
    (1002, 2, '2024-01-10', 26500, 'Delivered'),
    (1003, 3, '2024-01-15', 4300, 'Delivered'),
    (1004, 1, '2024-02-01', 3000, 'Delivered'),
    (1005, 4, '2024-02-10', 55800, 'Shipped'),
    (1006, 5, '2024-02-15', 7000, 'Delivered'),
    (1007, 2, '2024-03-01', 28500, 'Processing'),
    (1008, 6, '2024-03-05', 1050, 'Delivered'),
    (1009, 3, '2024-03-10', 4500, 'Shipped'),
    (1010, 7, '2024-03-15', 2300, 'Cancelled')
]
cursor.executemany("INSERT INTO orders VALUES (?,?,?,?,?)", orders)

# Insert Order Items
order_items = [
    (1, 1001, 1, 1, 55000),
    (2, 1001, 3, 1, 3500),
    (3, 1002, 2, 1, 25000),
    (4, 1002, 5, 1, 1500),
    (5, 1003, 4, 3, 800),
    (6, 1003, 9, 1, 600),
    (7, 1003, 10, 1, 450),
    (8, 1004, 6, 1, 3000),
    (9, 1005, 1, 1, 55000),
    (10, 1005, 4, 1, 800),
    (11, 1006, 7, 1, 4500),
    (12, 1006, 8, 1, 2500),
    (13, 1007, 2, 1, 25000),
    (14, 1007, 3, 1, 3500),
    (15, 1008, 9, 1, 600),
    (16, 1008, 10, 1, 450),
    (17, 1009, 7, 1, 4500),
    (18, 1010, 5, 1, 1500),
    (19, 1010, 4, 1, 800)
]
cursor.executemany("INSERT INTO order_items VALUES (?,?,?,?,?)", order_items)

conn.commit()

# Verify
print("✅ Practice database created successfully!")
print("\n📊 Tables created:")
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
for table in cursor.fetchall():
    cursor.execute(f"SELECT COUNT(*) FROM {table[0]}")
    count = cursor.fetchone()[0]
    print(f"   - {table[0]}: {count} records")

conn.close()
print("\n📁 Database saved as: practice_database.db")
print("🎯 Open with DB Browser for SQLite or use Python!")
```

### Run to Create Database
```cmd
python setup_practice_db.py
```

---

## ✅ Quick Checklist

### SQLite (Recommended for Beginners)
- [ ] Verify sqlite3 in Python
- [ ] Install DB Browser for SQLite
- [ ] Create practice database

### MySQL (Optional)
- [ ] Download MySQL Installer
- [ ] Install MySQL Server
- [ ] Set root password
- [ ] Add to PATH
- [ ] Install mysql-connector-python

### PostgreSQL (Optional)
- [ ] Download PostgreSQL
- [ ] Install with pgAdmin
- [ ] Set password
- [ ] Install psycopg2-binary

### Tools
- [ ] Install DBeaver (universal SQL tool)
- [ ] Install SQLAlchemy for Python

---

**Now you're ready to learn SQL! 🎉**

**Next Steps:**
1. Run `setup_practice_db.py` to create sample database
2. Open database in DB Browser or DBeaver
3. Start practicing with `03_SQL_Learning/` folder
