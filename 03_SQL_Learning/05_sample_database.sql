/*
=============================================================================
📚 SQL LEARNING - SAMPLE DATABASE FOR PRACTICE
=============================================================================
Author: Data Analyst Learning Project
Purpose: Practice database with sample data

🎯 This file creates:
   - Multiple related tables
   - Sample data for practice
   - Works with SQLite, MySQL, PostgreSQL
=============================================================================
*/

-- ============================================================================
-- 🔹 DROP TABLES (if running again)
-- ============================================================================

DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS categories;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS departments;


-- ============================================================================
-- 🔹 CREATE DEPARTMENTS TABLE
-- ============================================================================

CREATE TABLE departments (
    dept_id INTEGER PRIMARY KEY,
    dept_name VARCHAR(50) NOT NULL,
    location VARCHAR(50),
    budget DECIMAL(15, 2),
    created_at DATE
);

INSERT INTO departments VALUES 
(1, 'Engineering', 'Building A', 500000.00, '2020-01-15'),
(2, 'Sales', 'Building B', 350000.00, '2020-01-15'),
(3, 'Marketing', 'Building B', 280000.00, '2020-02-01'),
(4, 'Human Resources', 'Building A', 200000.00, '2020-01-15'),
(5, 'Finance', 'Building C', 320000.00, '2020-03-01'),
(6, 'IT Support', 'Building A', 250000.00, '2020-04-01');


-- ============================================================================
-- 🔹 CREATE EMPLOYEES TABLE
-- ============================================================================

CREATE TABLE employees (
    emp_id INTEGER PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(20),
    department VARCHAR(50),
    dept_id INTEGER,
    position VARCHAR(50),
    salary DECIMAL(10, 2),
    manager_id INTEGER,
    hire_date DATE,
    is_active BOOLEAN DEFAULT TRUE,
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id),
    FOREIGN KEY (manager_id) REFERENCES employees(emp_id)
);

INSERT INTO employees VALUES
-- Engineering Department
(1, 'Rajesh Kumar', 'rajesh.kumar@company.com', '9876543210', 'Engineering', 1, 'Engineering Manager', 120000.00, NULL, '2020-01-20', TRUE),
(2, 'Priya Sharma', 'priya.sharma@company.com', '9876543211', 'Engineering', 1, 'Senior Developer', 85000.00, 1, '2020-03-15', TRUE),
(3, 'Amit Patel', 'amit.patel@company.com', '9876543212', 'Engineering', 1, 'Developer', 65000.00, 1, '2021-06-01', TRUE),
(4, 'Sneha Gupta', 'sneha.gupta@company.com', '9876543213', 'Engineering', 1, 'Junior Developer', 45000.00, 2, '2022-01-10', TRUE),
(5, 'Vikram Singh', 'vikram.singh@company.com', '9876543214', 'Engineering', 1, 'Developer', 70000.00, 1, '2020-08-20', TRUE),

-- Sales Department
(6, 'Neha Reddy', 'neha.reddy@company.com', '9876543215', 'Sales', 2, 'Sales Manager', 110000.00, NULL, '2020-02-01', TRUE),
(7, 'Rahul Verma', 'rahul.verma@company.com', '9876543216', 'Sales', 2, 'Sales Executive', 55000.00, 6, '2021-03-15', TRUE),
(8, 'Anita Desai', 'anita.desai@company.com', '9876543217', 'Sales', 2, 'Sales Executive', 52000.00, 6, '2021-07-20', TRUE),
(9, 'Karthik Nair', 'karthik.nair@company.com', '9876543218', 'Sales', 2, 'Senior Sales', 75000.00, 6, '2020-05-10', TRUE),

-- Marketing Department
(10, 'Meera Iyer', 'meera.iyer@company.com', '9876543219', 'Marketing', 3, 'Marketing Manager', 95000.00, NULL, '2020-02-15', TRUE),
(11, 'Arjun Menon', 'arjun.menon@company.com', '9876543220', 'Marketing', 3, 'Content Writer', 48000.00, 10, '2021-09-01', TRUE),
(12, 'Divya Pillai', 'divya.pillai@company.com', '9876543221', 'Marketing', 3, 'Social Media Specialist', 50000.00, 10, '2022-02-14', TRUE),

-- Human Resources
(13, 'Sunita Rao', 'sunita.rao@company.com', '9876543222', 'Human Resources', 4, 'HR Manager', 90000.00, NULL, '2020-01-25', TRUE),
(14, 'Deepak Joshi', 'deepak.joshi@company.com', '9876543223', 'Human Resources', 4, 'HR Executive', 45000.00, 13, '2021-11-10', TRUE),

-- Finance
(15, 'Lakshmi Krishnan', 'lakshmi.k@company.com', '9876543224', 'Finance', 5, 'Finance Manager', 105000.00, NULL, '2020-03-10', TRUE),
(16, 'Ravi Shankar', 'ravi.shankar@company.com', '9876543225', 'Finance', 5, 'Accountant', 55000.00, 15, '2021-04-20', TRUE),
(17, 'Pooja Mehta', 'pooja.mehta@company.com', '9876543226', 'Finance', 5, 'Financial Analyst', 65000.00, 15, '2020-07-15', TRUE),

-- IT Support
(18, 'Sanjay Kapoor', 'sanjay.kapoor@company.com', '9876543227', 'IT Support', 6, 'IT Manager', 85000.00, NULL, '2020-04-15', TRUE),
(19, 'Kavitha Sundaram', 'kavitha.s@company.com', '9876543228', 'IT Support', 6, 'System Admin', 60000.00, 18, '2021-08-01', TRUE),
(20, 'Mohan Das', 'mohan.das@company.com', '9876543229', 'IT Support', 6, 'Help Desk', 40000.00, 18, '2022-03-20', FALSE);


-- ============================================================================
-- 🔹 CREATE CATEGORIES TABLE
-- ============================================================================

CREATE TABLE categories (
    category_id INTEGER PRIMARY KEY,
    category_name VARCHAR(50) NOT NULL,
    description TEXT
);

INSERT INTO categories VALUES
(1, 'Electronics', 'Electronic devices and accessories'),
(2, 'Clothing', 'Apparel and fashion items'),
(3, 'Books', 'Books and educational materials'),
(4, 'Home & Kitchen', 'Home appliances and kitchenware'),
(5, 'Sports', 'Sports equipment and accessories'),
(6, 'Beauty', 'Beauty and personal care products');


-- ============================================================================
-- 🔹 CREATE PRODUCTS TABLE
-- ============================================================================

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category_id INTEGER,
    category VARCHAR(50),
    price DECIMAL(10, 2),
    cost DECIMAL(10, 2),
    stock_quantity INTEGER,
    supplier VARCHAR(100),
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATE,
    FOREIGN KEY (category_id) REFERENCES categories(category_id)
);

INSERT INTO products VALUES
-- Electronics
(1, 'Laptop Pro 15', 1, 'Electronics', 75000.00, 60000.00, 50, 'TechCorp', TRUE, '2023-01-10'),
(2, 'Wireless Mouse', 1, 'Electronics', 1500.00, 800.00, 200, 'TechCorp', TRUE, '2023-01-10'),
(3, 'Bluetooth Headphones', 1, 'Electronics', 3500.00, 2000.00, 150, 'AudioMax', TRUE, '2023-02-15'),
(4, 'USB-C Hub', 1, 'Electronics', 2500.00, 1500.00, 100, 'TechCorp', TRUE, '2023-03-01'),
(5, 'Mechanical Keyboard', 1, 'Electronics', 5000.00, 3000.00, 75, 'KeyMaster', TRUE, '2023-01-20'),

-- Clothing
(6, 'Cotton T-Shirt', 2, 'Clothing', 599.00, 250.00, 500, 'FashionHub', TRUE, '2023-01-05'),
(7, 'Denim Jeans', 2, 'Clothing', 1999.00, 1000.00, 200, 'FashionHub', TRUE, '2023-01-05'),
(8, 'Winter Jacket', 2, 'Clothing', 3999.00, 2500.00, 80, 'WarmWear', TRUE, '2023-02-01'),
(9, 'Running Shoes', 2, 'Clothing', 4500.00, 2800.00, 120, 'SportyFit', TRUE, '2023-02-10'),

-- Books
(10, 'Python Programming', 3, 'Books', 650.00, 400.00, 100, 'BookWorld', TRUE, '2023-01-15'),
(11, 'Data Science Handbook', 3, 'Books', 850.00, 500.00, 80, 'BookWorld', TRUE, '2023-01-15'),
(12, 'Machine Learning Basics', 3, 'Books', 750.00, 450.00, 90, 'TechBooks', TRUE, '2023-02-20'),
(13, 'SQL for Beginners', 3, 'Books', 450.00, 250.00, 150, 'BookWorld', TRUE, '2023-03-01'),

-- Home & Kitchen
(14, 'Coffee Maker', 4, 'Home & Kitchen', 4500.00, 3000.00, 40, 'HomeApply', TRUE, '2023-01-25'),
(15, 'Air Fryer', 4, 'Home & Kitchen', 6500.00, 4500.00, 30, 'HomeApply', TRUE, '2023-02-10'),
(16, 'Non-Stick Pan Set', 4, 'Home & Kitchen', 2500.00, 1500.00, 60, 'KitchenPro', TRUE, '2023-01-30'),

-- Sports
(17, 'Yoga Mat', 5, 'Sports', 1200.00, 600.00, 100, 'FitGear', TRUE, '2023-02-01'),
(18, 'Dumbbells Set', 5, 'Sports', 3500.00, 2200.00, 50, 'FitGear', TRUE, '2023-02-15'),
(19, 'Cricket Bat', 5, 'Sports', 2800.00, 1800.00, 40, 'SportMax', TRUE, '2023-03-05'),

-- Beauty
(20, 'Face Moisturizer', 6, 'Beauty', 899.00, 400.00, 200, 'GlowUp', TRUE, '2023-01-20'),
(21, 'Sunscreen SPF 50', 6, 'Beauty', 650.00, 300.00, 250, 'GlowUp', TRUE, '2023-02-01'),
(22, 'Hair Serum', 6, 'Beauty', 750.00, 350.00, 180, 'HairCare', FALSE, '2023-01-15');


-- ============================================================================
-- 🔹 CREATE CUSTOMERS TABLE
-- ============================================================================

CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(20),
    city VARCHAR(50),
    state VARCHAR(50),
    registration_date DATE,
    loyalty_points INTEGER DEFAULT 0
);

INSERT INTO customers VALUES
(1, 'Arun Sharma', 'arun.sharma@email.com', '9898989801', 'Mumbai', 'Maharashtra', '2023-01-15', 1500),
(2, 'Bhavna Patel', 'bhavna.patel@email.com', '9898989802', 'Ahmedabad', 'Gujarat', '2023-01-20', 2200),
(3, 'Chetan Kumar', 'chetan.kumar@email.com', '9898989803', 'Bangalore', 'Karnataka', '2023-02-01', 800),
(4, 'Deepa Nair', 'deepa.nair@email.com', '9898989804', 'Chennai', 'Tamil Nadu', '2023-02-10', 3500),
(5, 'Eshan Gupta', 'eshan.gupta@email.com', '9898989805', 'Delhi', 'Delhi', '2023-02-15', 1200),
(6, 'Fatima Khan', 'fatima.khan@email.com', '9898989806', 'Hyderabad', 'Telangana', '2023-03-01', 900),
(7, 'Gaurav Singh', 'gaurav.singh@email.com', '9898989807', 'Pune', 'Maharashtra', '2023-03-10', 2800),
(8, 'Hema Reddy', 'hema.reddy@email.com', '9898989808', 'Bangalore', 'Karnataka', '2023-03-15', 1600),
(9, 'Irfan Ahmed', 'irfan.ahmed@email.com', '9898989809', 'Mumbai', 'Maharashtra', '2023-03-20', 500),
(10, 'Jaya Krishnan', 'jaya.krishnan@email.com', '9898989810', 'Kochi', 'Kerala', '2023-04-01', 4200),
(11, 'Kartik Mehta', 'kartik.mehta@email.com', '9898989811', 'Jaipur', 'Rajasthan', '2023-04-10', 0),
(12, 'Lata Deshmukh', 'lata.deshmukh@email.com', '9898989812', 'Nagpur', 'Maharashtra', '2023-04-15', 1100);


-- ============================================================================
-- 🔹 CREATE ORDERS TABLE
-- ============================================================================

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date DATE,
    status VARCHAR(20),
    payment_method VARCHAR(30),
    shipping_address TEXT,
    total_amount DECIMAL(12, 2),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

INSERT INTO orders VALUES
(1001, 1, '2024-01-05', 'Delivered', 'Credit Card', 'Mumbai, Maharashtra', 78500.00),
(1002, 2, '2024-01-08', 'Delivered', 'UPI', 'Ahmedabad, Gujarat', 5500.00),
(1003, 3, '2024-01-10', 'Delivered', 'Debit Card', 'Bangalore, Karnataka', 12500.00),
(1004, 4, '2024-01-15', 'Delivered', 'Net Banking', 'Chennai, Tamil Nadu', 8999.00),
(1005, 5, '2024-01-18', 'Shipped', 'UPI', 'Delhi, Delhi', 2400.00),
(1006, 1, '2024-01-20', 'Delivered', 'Credit Card', 'Mumbai, Maharashtra', 4500.00),
(1007, 6, '2024-01-25', 'Delivered', 'COD', 'Hyderabad, Telangana', 3500.00),
(1008, 7, '2024-01-28', 'Processing', 'Credit Card', 'Pune, Maharashtra', 15000.00),
(1009, 2, '2024-02-01', 'Delivered', 'UPI', 'Ahmedabad, Gujarat', 6800.00),
(1010, 8, '2024-02-05', 'Delivered', 'Debit Card', 'Bangalore, Karnataka', 4200.00),
(1011, 4, '2024-02-08', 'Shipped', 'Net Banking', 'Chennai, Tamil Nadu', 9500.00),
(1012, 9, '2024-02-10', 'Cancelled', 'UPI', 'Mumbai, Maharashtra', 2500.00),
(1013, 10, '2024-02-15', 'Delivered', 'Credit Card', 'Kochi, Kerala', 82000.00),
(1014, 3, '2024-02-18', 'Delivered', 'UPI', 'Bangalore, Karnataka', 3200.00),
(1015, 5, '2024-02-20', 'Processing', 'COD', 'Delhi, Delhi', 7500.00),
(1016, 1, '2024-02-25', 'Delivered', 'Credit Card', 'Mumbai, Maharashtra', 11500.00),
(1017, 7, '2024-03-01', 'Delivered', 'UPI', 'Pune, Maharashtra', 5600.00),
(1018, 11, '2024-03-05', 'Shipped', 'Debit Card', 'Jaipur, Rajasthan', 8500.00),
(1019, 12, '2024-03-08', 'Delivered', 'Net Banking', 'Nagpur, Maharashtra', 4100.00),
(1020, 6, '2024-03-10', 'Processing', 'UPI', 'Hyderabad, Telangana', 6200.00);


-- ============================================================================
-- 🔹 CREATE ORDER ITEMS TABLE
-- ============================================================================

CREATE TABLE order_items (
    item_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    unit_price DECIMAL(10, 2),
    discount_pct DECIMAL(5, 2) DEFAULT 0,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

INSERT INTO order_items VALUES
-- Order 1001
(1, 1001, 1, 1, 75000.00, 0),
(2, 1001, 2, 1, 1500.00, 0),
(3, 1001, 4, 1, 2000.00, 20),

-- Order 1002
(4, 1002, 3, 1, 3500.00, 0),
(5, 1002, 17, 1, 1000.00, 16.67),
(6, 1002, 21, 1, 1000.00, 35),

-- Order 1003
(7, 1003, 5, 1, 5000.00, 0),
(8, 1003, 15, 1, 6500.00, 0),
(9, 1003, 13, 2, 450.00, 0),

-- Order 1004
(10, 1004, 7, 2, 1999.00, 0),
(11, 1004, 6, 5, 599.00, 0),
(12, 1004, 8, 1, 2000.00, 49.99),

-- Order 1005
(13, 1005, 10, 2, 650.00, 0),
(14, 1005, 11, 1, 850.00, 0),
(15, 1005, 12, 1, 250.00, 66.67),

-- Order 1006
(16, 1006, 14, 1, 4500.00, 0),

-- Order 1007
(17, 1007, 3, 1, 3500.00, 0),

-- Order 1008
(18, 1008, 9, 2, 4500.00, 0),
(19, 1008, 18, 1, 3500.00, 0),
(20, 1008, 17, 2, 1200.00, 0),

-- Order 1009
(21, 1009, 16, 2, 2500.00, 0),
(22, 1009, 20, 2, 899.00, 0),

-- Order 1010
(23, 1010, 19, 1, 2800.00, 0),
(24, 1010, 6, 2, 599.00, 0),
(25, 1010, 21, 1, 650.00, 0),

-- Order 1011
(26, 1011, 5, 1, 5000.00, 0),
(27, 1011, 2, 3, 1500.00, 0),

-- Order 1012 (Cancelled - but items still recorded)
(28, 1012, 4, 1, 2500.00, 0),

-- Order 1013
(29, 1013, 1, 1, 75000.00, 0),
(30, 1013, 5, 1, 5000.00, 0),
(31, 1013, 3, 1, 2000.00, 42.86),

-- Order 1014
(32, 1014, 18, 1, 3200.00, 8.57),

-- Order 1015
(33, 1015, 15, 1, 6500.00, 0),
(34, 1015, 17, 1, 1000.00, 16.67),

-- Order 1016
(35, 1016, 9, 2, 4500.00, 0),
(36, 1016, 6, 4, 599.00, 0),

-- Order 1017
(37, 1017, 14, 1, 4500.00, 0),
(38, 1017, 21, 2, 550.00, 15.38),

-- Order 1018
(39, 1018, 8, 2, 3999.00, 0),
(40, 1018, 21, 1, 502.00, 22.77),

-- Order 1019
(41, 1019, 19, 1, 2800.00, 0),
(42, 1019, 6, 2, 599.00, 0),

-- Order 1020
(43, 1020, 3, 1, 3500.00, 0),
(44, 1020, 4, 1, 2500.00, 0),
(45, 1020, 21, 1, 200.00, 69.23);


-- ============================================================================
-- 🔹 VERIFY DATA
-- ============================================================================

-- Count records in each table
SELECT 'departments' AS table_name, COUNT(*) AS record_count FROM departments
UNION ALL SELECT 'employees', COUNT(*) FROM employees
UNION ALL SELECT 'categories', COUNT(*) FROM categories
UNION ALL SELECT 'products', COUNT(*) FROM products
UNION ALL SELECT 'customers', COUNT(*) FROM customers
UNION ALL SELECT 'orders', COUNT(*) FROM orders
UNION ALL SELECT 'order_items', COUNT(*) FROM order_items;


-- ============================================================================
-- 📋 TABLE RELATIONSHIPS (Entity Relationship)
-- ============================================================================

/*
╔════════════════════════════════════════════════════════════════════════════╗
║                           DATABASE SCHEMA                                   ║
╠════════════════════════════════════════════════════════════════════════════╣
║                                                                             ║
║   departments ─────┬───── employees                                        ║
║                    │      (dept_id → dept_id)                              ║
║                    │      (manager_id → emp_id) [self-reference]           ║
║                                                                             ║
║   categories ──────┬───── products                                         ║
║                    │      (category_id → category_id)                      ║
║                                                                             ║
║   customers ───────┬───── orders ────────┬───── order_items                ║
║                    │      (customer_id)   │      (order_id)                 ║
║                    │                      │                                 ║
║   products ────────────────────────────────────── order_items              ║
║                                                   (product_id)              ║
║                                                                             ║
╚════════════════════════════════════════════════════════════════════════════╝

Use these tables to practice:
- Basic SELECT queries
- JOINs between tables  
- Aggregations and GROUP BY
- Subqueries and CTEs
- Window functions
*/


-- ============================================================================
-- 💡 SAMPLE QUERIES TO TRY
-- ============================================================================

-- 1. Find top 5 selling products
SELECT p.product_name, SUM(oi.quantity) AS total_sold
FROM products p
JOIN order_items oi ON p.product_id = oi.product_id
GROUP BY p.product_id, p.product_name
ORDER BY total_sold DESC
LIMIT 5;

-- 2. Revenue by category
SELECT p.category, SUM(oi.quantity * oi.unit_price) AS revenue
FROM products p
JOIN order_items oi ON p.product_id = oi.product_id
GROUP BY p.category
ORDER BY revenue DESC;

-- 3. Customer order summary
SELECT 
    c.name,
    COUNT(o.order_id) AS order_count,
    SUM(o.total_amount) AS total_spent
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.name
ORDER BY total_spent DESC;

-- 4. Monthly sales trend
SELECT 
    strftime('%Y-%m', order_date) AS month,  -- SQLite
    -- DATE_FORMAT(order_date, '%Y-%m') AS month,  -- MySQL
    COUNT(*) AS order_count,
    SUM(total_amount) AS revenue
FROM orders
WHERE status != 'Cancelled'
GROUP BY strftime('%Y-%m', order_date)
ORDER BY month;

-- 5. Department salary analysis
SELECT 
    department,
    COUNT(*) AS emp_count,
    MIN(salary) AS min_salary,
    MAX(salary) AS max_salary,
    ROUND(AVG(salary), 2) AS avg_salary
FROM employees
GROUP BY department
ORDER BY avg_salary DESC;
