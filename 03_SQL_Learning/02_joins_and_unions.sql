/*
=============================================================================
📚 SQL LEARNING - LESSON 2: JOINS AND UNIONS
=============================================================================
Author: Data Analyst Learning Project
Purpose: Learn to combine data from multiple tables

🎯 What you will learn:
   - INNER JOIN
   - LEFT JOIN
   - RIGHT JOIN
   - FULL OUTER JOIN
   - CROSS JOIN
   - SELF JOIN
   - UNION and UNION ALL
=============================================================================
*/

-- ============================================================================
-- 📋 SAMPLE TABLES FOR PRACTICE
-- ============================================================================

/*
TABLE: employees
+----+--------+------------+--------+
| id | name   | dept_id    | salary |
+----+--------+------------+--------+
| 1  | Rahul  | 101        | 50000  |
| 2  | Priya  | 102        | 45000  |
| 3  | Amit   | 101        | 55000  |
| 4  | Sneha  | 103        | 48000  |
| 5  | Vikram | NULL       | 52000  |  -- No department assigned
+----+--------+------------+--------+

TABLE: departments
+---------+------------+--------+
| dept_id | dept_name  | budget |
+---------+------------+--------+
| 101     | IT         | 500000 |
| 102     | HR         | 200000 |
| 103     | Sales      | 400000 |
| 104     | Marketing  | 300000 |  -- No employees in this dept
+---------+------------+--------+
*/


-- ============================================================================
-- 🔹 SECTION 1: INNER JOIN
-- ============================================================================
-- Returns only matching rows from both tables

-- Basic INNER JOIN
SELECT 
    e.name,
    e.salary,
    d.dept_name,
    d.budget
FROM employees e
INNER JOIN departments d ON e.dept_id = d.dept_id;

/*
Result: Only employees WITH a department (Vikram excluded)
        Only departments WITH employees (Marketing excluded)
+--------+--------+-----------+--------+
| name   | salary | dept_name | budget |
+--------+--------+-----------+--------+
| Rahul  | 50000  | IT        | 500000 |
| Priya  | 45000  | HR        | 200000 |
| Amit   | 55000  | IT        | 500000 |
| Sneha  | 48000  | Sales     | 400000 |
+--------+--------+-----------+--------+
*/

-- INNER JOIN with additional conditions
SELECT 
    e.name,
    e.salary,
    d.dept_name
FROM employees e
INNER JOIN departments d ON e.dept_id = d.dept_id
WHERE e.salary > 45000
ORDER BY e.salary DESC;


-- ============================================================================
-- 🔹 SECTION 2: LEFT JOIN (LEFT OUTER JOIN)
-- ============================================================================
-- Returns ALL rows from left table + matching rows from right table

SELECT 
    e.name,
    e.salary,
    d.dept_name,
    COALESCE(d.dept_name, 'No Department') AS dept_display
FROM employees e
LEFT JOIN departments d ON e.dept_id = d.dept_id;

/*
Result: All employees (including Vikram with NULL department)
+--------+--------+-----------+----------------+
| name   | salary | dept_name | dept_display   |
+--------+--------+-----------+----------------+
| Rahul  | 50000  | IT        | IT             |
| Priya  | 45000  | HR        | HR             |
| Amit   | 55000  | IT        | IT             |
| Sneha  | 48000  | Sales     | Sales          |
| Vikram | 52000  | NULL      | No Department  |
+--------+--------+-----------+----------------+
*/

-- Find employees without a department
SELECT 
    e.name,
    e.salary
FROM employees e
LEFT JOIN departments d ON e.dept_id = d.dept_id
WHERE d.dept_id IS NULL;


-- ============================================================================
-- 🔹 SECTION 3: RIGHT JOIN (RIGHT OUTER JOIN)
-- ============================================================================
-- Returns ALL rows from right table + matching rows from left table

SELECT 
    d.dept_name,
    d.budget,
    e.name,
    e.salary
FROM employees e
RIGHT JOIN departments d ON e.dept_id = d.dept_id;

/*
Result: All departments (including Marketing with no employees)
+-----------+--------+--------+--------+
| dept_name | budget | name   | salary |
+-----------+--------+--------+--------+
| IT        | 500000 | Rahul  | 50000  |
| IT        | 500000 | Amit   | 55000  |
| HR        | 200000 | Priya  | 45000  |
| Sales     | 400000 | Sneha  | 48000  |
| Marketing | 300000 | NULL   | NULL   |
+-----------+--------+--------+--------+
*/

-- Find departments without employees
SELECT 
    d.dept_name,
    d.budget
FROM employees e
RIGHT JOIN departments d ON e.dept_id = d.dept_id
WHERE e.id IS NULL;


-- ============================================================================
-- 🔹 SECTION 4: FULL OUTER JOIN
-- ============================================================================
-- Returns ALL rows from BOTH tables (with NULLs where no match)
-- Note: MySQL doesn't support FULL OUTER JOIN directly

-- MySQL workaround using UNION
SELECT 
    e.name,
    d.dept_name
FROM employees e
LEFT JOIN departments d ON e.dept_id = d.dept_id

UNION

SELECT 
    e.name,
    d.dept_name
FROM employees e
RIGHT JOIN departments d ON e.dept_id = d.dept_id;

-- In PostgreSQL/SQL Server, you can use:
-- SELECT * FROM employees e
-- FULL OUTER JOIN departments d ON e.dept_id = d.dept_id;


-- ============================================================================
-- 🔹 SECTION 5: CROSS JOIN
-- ============================================================================
-- Returns Cartesian product (every row from A with every row from B)

SELECT 
    e.name,
    d.dept_name
FROM employees e
CROSS JOIN departments d;

-- Use case: Generate all possible combinations
SELECT 
    p.product_name,
    c.color_name
FROM products p
CROSS JOIN colors c;


-- ============================================================================
-- 🔹 SECTION 6: SELF JOIN
-- ============================================================================
-- Join a table with itself (useful for hierarchical data)

/*
TABLE: employees_with_manager
+----+--------+-----------+------------+
| id | name   | salary    | manager_id |
+----+--------+-----------+------------+
| 1  | Raj    | 100000    | NULL       |  -- CEO
| 2  | Priya  | 80000     | 1          |  -- Reports to Raj
| 3  | Amit   | 60000     | 2          |  -- Reports to Priya
| 4  | Sneha  | 55000     | 2          |  -- Reports to Priya
+----+--------+-----------+------------+
*/

-- Find employees with their manager names
SELECT 
    e.name AS employee,
    e.salary AS employee_salary,
    m.name AS manager,
    m.salary AS manager_salary
FROM employees_with_manager e
LEFT JOIN employees_with_manager m ON e.manager_id = m.id;

-- Find employees earning more than their manager
SELECT 
    e.name AS employee,
    e.salary AS employee_salary,
    m.name AS manager,
    m.salary AS manager_salary
FROM employees_with_manager e
INNER JOIN employees_with_manager m ON e.manager_id = m.id
WHERE e.salary > m.salary;


-- ============================================================================
-- 🔹 SECTION 7: MULTIPLE JOINS
-- ============================================================================

/*
TABLE: orders
+----+------------+-------------+--------+
| id | order_date | customer_id | amount |
+----+------------+-------------+--------+

TABLE: customers
+----+--------+------+
| id | name   | city |
+----+--------+------+

TABLE: order_items
+----+----------+------------+-----+
| id | order_id | product_id | qty |
+----+----------+------------+-----+
*/

-- Join 3 tables
SELECT 
    c.name AS customer,
    o.order_date,
    o.amount,
    p.product_name,
    oi.qty
FROM orders o
INNER JOIN customers c ON o.customer_id = c.id
INNER JOIN order_items oi ON o.id = oi.order_id
INNER JOIN products p ON oi.product_id = p.id
WHERE o.order_date >= '2024-01-01'
ORDER BY o.order_date DESC;


-- ============================================================================
-- 🔹 SECTION 8: UNION AND UNION ALL
-- ============================================================================
-- Combine results from multiple queries

-- UNION (removes duplicates)
SELECT name, 'Employee' AS type FROM employees
UNION
SELECT name, 'Manager' AS type FROM managers;

-- UNION ALL (keeps duplicates, faster)
SELECT city FROM employees
UNION ALL
SELECT city FROM customers;

-- Count from union
SELECT 'Employees' AS category, COUNT(*) AS count FROM employees
UNION ALL
SELECT 'Departments', COUNT(*) FROM departments
UNION ALL
SELECT 'Products', COUNT(*) FROM products;

-- Combine current and historical data
SELECT order_id, amount, order_date FROM current_orders
UNION ALL
SELECT order_id, amount, order_date FROM archived_orders
ORDER BY order_date DESC;


-- ============================================================================
-- 🔹 SECTION 9: JOIN COMPARISON CHART
-- ============================================================================

/*
╔═══════════════════════════════════════════════════════════════════════════╗
║ JOIN TYPE       │ DESCRIPTION                        │ RETURNS            ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ INNER JOIN      │ Only matching rows                 │ Intersection       ║
║ LEFT JOIN       │ All from left + matching right     │ All left + match   ║
║ RIGHT JOIN      │ All from right + matching left     │ All right + match  ║
║ FULL OUTER JOIN │ All rows from both tables          │ Union of both      ║
║ CROSS JOIN      │ Every combination (A × B)          │ Cartesian product  ║
║ SELF JOIN       │ Table joined with itself           │ Hierarchical data  ║
╚═══════════════════════════════════════════════════════════════════════════╝

UNION vs UNION ALL:
- UNION: Combines results, removes duplicates (slower)
- UNION ALL: Combines results, keeps duplicates (faster)
*/


-- ============================================================================
-- 💡 PRACTICE EXERCISES
-- ============================================================================

/*
Exercise 1: Write queries to:
   - List all employees with their department names
   - Find departments with no employees
   - Find employees without a department

Exercise 2: Write queries to:
   - Show orders with customer names and product details
   - Find customers who have never placed an order
   - List products that have never been ordered

Exercise 3: Write a self-join query to:
   - Show employee-manager pairs
   - Find employees who earn more than their manager
   - Count employees per manager

Exercise 4: Use UNION to:
   - Combine active and inactive customers
   - Get all unique cities from employees and customers
   - Create a summary count of different entities
*/
