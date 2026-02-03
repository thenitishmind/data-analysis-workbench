/*
=============================================================================
📚 SQL LEARNING - LESSON 4: SUBQUERIES AND CTEs
=============================================================================
Author: Data Analyst Learning Project
Purpose: Learn advanced querying techniques

🎯 What you will learn:
   - Subqueries (nested queries)
   - Correlated subqueries
   - Common Table Expressions (CTEs)
   - EXISTS and IN operators
=============================================================================
*/

-- ============================================================================
-- 🔹 SECTION 1: SUBQUERIES IN WHERE CLAUSE
-- ============================================================================

-- Find employees with salary above average
SELECT name, salary
FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);

-- Find employees in the department with highest budget
SELECT name, department
FROM employees
WHERE dept_id = (
    SELECT dept_id 
    FROM departments 
    ORDER BY budget DESC 
    LIMIT 1
);

-- Find employees who joined after the latest hire in IT
SELECT name, join_date
FROM employees
WHERE join_date > (
    SELECT MAX(join_date) 
    FROM employees 
    WHERE department = 'IT'
);


-- ============================================================================
-- 🔹 SECTION 2: SUBQUERIES WITH IN
-- ============================================================================

-- Find employees in departments with budget > 300000
SELECT name, department
FROM employees
WHERE dept_id IN (
    SELECT dept_id 
    FROM departments 
    WHERE budget > 300000
);

-- Find products that have been ordered
SELECT product_name, price
FROM products
WHERE product_id IN (
    SELECT DISTINCT product_id 
    FROM order_items
);

-- Find products that have NEVER been ordered
SELECT product_name, price
FROM products
WHERE product_id NOT IN (
    SELECT DISTINCT product_id 
    FROM order_items
    WHERE product_id IS NOT NULL
);


-- ============================================================================
-- 🔹 SECTION 3: SUBQUERIES IN FROM CLAUSE (Derived Tables)
-- ============================================================================

-- Get department statistics and filter
SELECT *
FROM (
    SELECT 
        department,
        COUNT(*) AS emp_count,
        AVG(salary) AS avg_salary,
        SUM(salary) AS total_salary
    FROM employees
    GROUP BY department
) AS dept_stats
WHERE avg_salary > 50000
ORDER BY total_salary DESC;

-- Calculate salary percentile using derived table
SELECT 
    e.name,
    e.salary,
    stats.avg_salary,
    e.salary - stats.avg_salary AS diff_from_avg
FROM employees e
CROSS JOIN (
    SELECT AVG(salary) AS avg_salary 
    FROM employees
) AS stats
ORDER BY diff_from_avg DESC;


-- ============================================================================
-- 🔹 SECTION 4: SUBQUERIES IN SELECT CLAUSE
-- ============================================================================

-- Add calculated columns using subqueries
SELECT 
    name,
    salary,
    (SELECT AVG(salary) FROM employees) AS company_avg,
    salary - (SELECT AVG(salary) FROM employees) AS diff_from_avg,
    ROUND(salary * 100.0 / (SELECT SUM(salary) FROM employees), 2) AS salary_pct
FROM employees
ORDER BY salary DESC;

-- Get related counts
SELECT 
    d.dept_name,
    d.budget,
    (SELECT COUNT(*) FROM employees e WHERE e.dept_id = d.dept_id) AS emp_count
FROM departments d;


-- ============================================================================
-- 🔹 SECTION 5: CORRELATED SUBQUERIES
-- ============================================================================
-- Subquery references the outer query (executed for each row)

-- Find employees earning more than their department average
SELECT name, department, salary
FROM employees e1
WHERE salary > (
    SELECT AVG(salary) 
    FROM employees e2 
    WHERE e2.department = e1.department
);

-- Find the highest paid employee in each department
SELECT name, department, salary
FROM employees e1
WHERE salary = (
    SELECT MAX(salary) 
    FROM employees e2 
    WHERE e2.department = e1.department
);

-- Find employees with the second highest salary in their department
SELECT name, department, salary
FROM employees e1
WHERE 2 = (
    SELECT COUNT(DISTINCT salary) 
    FROM employees e2 
    WHERE e2.department = e1.department 
    AND e2.salary >= e1.salary
);


-- ============================================================================
-- 🔹 SECTION 6: EXISTS AND NOT EXISTS
-- ============================================================================
-- More efficient than IN for large datasets

-- Find customers who have placed orders
SELECT c.name, c.email
FROM customers c
WHERE EXISTS (
    SELECT 1 
    FROM orders o 
    WHERE o.customer_id = c.id
);

-- Find customers who have NEVER placed orders
SELECT c.name, c.email
FROM customers c
WHERE NOT EXISTS (
    SELECT 1 
    FROM orders o 
    WHERE o.customer_id = c.id
);

-- Find departments with at least one high-earning employee
SELECT d.dept_name
FROM departments d
WHERE EXISTS (
    SELECT 1 
    FROM employees e 
    WHERE e.dept_id = d.dept_id 
    AND e.salary > 80000
);


-- ============================================================================
-- 🔹 SECTION 7: COMMON TABLE EXPRESSIONS (CTEs)
-- ============================================================================
-- WITH clause - Makes complex queries more readable

-- Basic CTE
WITH high_earners AS (
    SELECT name, department, salary
    FROM employees
    WHERE salary > 70000
)
SELECT * FROM high_earners
ORDER BY salary DESC;

-- Multiple CTEs
WITH 
dept_stats AS (
    SELECT 
        department,
        COUNT(*) AS emp_count,
        AVG(salary) AS avg_salary
    FROM employees
    GROUP BY department
),
high_performing_depts AS (
    SELECT department
    FROM dept_stats
    WHERE emp_count >= 3 AND avg_salary > 50000
)
SELECT e.*
FROM employees e
WHERE e.department IN (SELECT department FROM high_performing_depts);

-- CTE for readability
WITH 
monthly_revenue AS (
    SELECT 
        DATE_FORMAT(order_date, '%Y-%m') AS month,
        SUM(amount) AS revenue
    FROM orders
    GROUP BY DATE_FORMAT(order_date, '%Y-%m')
),
monthly_growth AS (
    SELECT 
        month,
        revenue,
        LAG(revenue) OVER (ORDER BY month) AS prev_revenue,
        revenue - LAG(revenue) OVER (ORDER BY month) AS growth
    FROM monthly_revenue
)
SELECT 
    month,
    revenue,
    prev_revenue,
    growth,
    ROUND(growth * 100.0 / prev_revenue, 2) AS growth_pct
FROM monthly_growth
WHERE prev_revenue IS NOT NULL;


-- ============================================================================
-- 🔹 SECTION 8: RECURSIVE CTEs
-- ============================================================================
-- For hierarchical data (like org charts)

-- Employee hierarchy (manager-employee relationships)
WITH RECURSIVE emp_hierarchy AS (
    -- Base case: Top-level managers (no manager)
    SELECT 
        id, 
        name, 
        manager_id, 
        1 AS level,
        name AS path
    FROM employees
    WHERE manager_id IS NULL
    
    UNION ALL
    
    -- Recursive case: Employees with managers
    SELECT 
        e.id, 
        e.name, 
        e.manager_id, 
        h.level + 1,
        CONCAT(h.path, ' > ', e.name)
    FROM employees e
    INNER JOIN emp_hierarchy h ON e.manager_id = h.id
)
SELECT * FROM emp_hierarchy
ORDER BY path;

-- Generate date series
WITH RECURSIVE date_series AS (
    SELECT '2024-01-01' AS date
    UNION ALL
    SELECT DATE_ADD(date, INTERVAL 1 DAY)
    FROM date_series
    WHERE date < '2024-01-31'
)
SELECT * FROM date_series;


-- ============================================================================
-- 🔹 SECTION 9: PRACTICAL EXAMPLES
-- ============================================================================

-- Example 1: Complete Sales Analysis with CTEs
WITH 
-- Calculate product metrics
product_metrics AS (
    SELECT 
        p.product_id,
        p.product_name,
        p.category,
        COUNT(DISTINCT o.order_id) AS order_count,
        SUM(oi.quantity) AS total_qty,
        SUM(oi.quantity * oi.unit_price) AS revenue
    FROM products p
    LEFT JOIN order_items oi ON p.product_id = oi.product_id
    LEFT JOIN orders o ON oi.order_id = o.order_id
    GROUP BY p.product_id, p.product_name, p.category
),
-- Category totals
category_totals AS (
    SELECT 
        category,
        SUM(revenue) AS category_revenue
    FROM product_metrics
    GROUP BY category
)
SELECT 
    pm.product_name,
    pm.category,
    pm.order_count,
    pm.total_qty,
    pm.revenue,
    ROUND(pm.revenue * 100.0 / ct.category_revenue, 2) AS pct_of_category
FROM product_metrics pm
JOIN category_totals ct ON pm.category = ct.category
WHERE pm.revenue > 0
ORDER BY pm.category, pm.revenue DESC;

-- Example 2: Find Top N per Group
WITH ranked_employees AS (
    SELECT 
        name,
        department,
        salary,
        ROW_NUMBER() OVER (PARTITION BY department ORDER BY salary DESC) AS rank
    FROM employees
)
SELECT name, department, salary
FROM ranked_employees
WHERE rank <= 3
ORDER BY department, rank;

-- Example 3: Year-over-Year Comparison
WITH yearly_sales AS (
    SELECT 
        YEAR(order_date) AS year,
        SUM(amount) AS revenue
    FROM orders
    GROUP BY YEAR(order_date)
)
SELECT 
    y1.year,
    y1.revenue AS current_revenue,
    y2.revenue AS prev_year_revenue,
    y1.revenue - y2.revenue AS yoy_growth,
    ROUND((y1.revenue - y2.revenue) * 100.0 / y2.revenue, 2) AS yoy_growth_pct
FROM yearly_sales y1
LEFT JOIN yearly_sales y2 ON y1.year = y2.year + 1
ORDER BY y1.year;


-- ============================================================================
-- 📋 SUBQUERY VS CTE COMPARISON
-- ============================================================================

/*
╔═══════════════════════════════════════════════════════════════════════════╗
║ FEATURE         │ SUBQUERY                │ CTE                          ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ Readability     │ Can be complex          │ More readable                ║
║ Reusability     │ Must repeat             │ Can reference multiple times ║
║ Recursive       │ Not possible            │ Supports recursion           ║
║ Performance     │ May execute multiple    │ Often optimized              ║
║ Debugging       │ Harder                  │ Easier (step by step)        ║
╚═══════════════════════════════════════════════════════════════════════════╝

When to use SUBQUERY:
- Simple one-time calculations
- WHERE clause conditions
- Quick inline calculations

When to use CTE:
- Complex multi-step logic
- Need to reference same data multiple times
- Hierarchical/recursive queries
- Better readability needed
*/


-- ============================================================================
-- 💡 PRACTICE EXERCISES
-- ============================================================================

/*
Exercise 1: Using subqueries:
   - Find products priced above average
   - Find customers who spent more than $1000 total
   - Find employees in the smallest department

Exercise 2: Using CTEs:
   - Calculate running totals of daily sales
   - Find month-over-month growth rates
   - Rank products by revenue within each category

Exercise 3: Correlated subqueries:
   - Find top earner in each department
   - Find orders larger than customer's average order
   - Find products with below-category-average price

Exercise 4: Recursive CTE:
   - Build an organization chart
   - Generate a sequence of dates
   - Calculate cumulative values
*/
