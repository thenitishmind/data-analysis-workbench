/*
=============================================================================
📚 SQL LEARNING - LESSON 3: AGGREGATIONS
=============================================================================
Author: Data Analyst Learning Project
Purpose: Learn aggregate functions and grouping - Essential for analysis!

🎯 What you will learn:
   - Aggregate functions (COUNT, SUM, AVG, MIN, MAX)
   - GROUP BY clause
   - HAVING clause (filtering groups)
   - Window functions basics
=============================================================================
*/

-- ============================================================================
-- 🔹 SECTION 1: AGGREGATE FUNCTIONS
-- ============================================================================

-- COUNT - Count rows
SELECT COUNT(*) AS total_employees FROM employees;

-- COUNT with column (excludes NULL values)
SELECT COUNT(email) AS employees_with_email FROM employees;

-- COUNT DISTINCT - Unique values
SELECT COUNT(DISTINCT department) AS unique_departments FROM employees;

-- SUM - Total of numeric column
SELECT SUM(salary) AS total_salary_expense FROM employees;

-- AVG - Average
SELECT AVG(salary) AS average_salary FROM employees;
SELECT ROUND(AVG(salary), 2) AS average_salary FROM employees;

-- MIN and MAX
SELECT 
    MIN(salary) AS lowest_salary,
    MAX(salary) AS highest_salary,
    MAX(salary) - MIN(salary) AS salary_range
FROM employees;

-- Multiple aggregations together
SELECT 
    COUNT(*) AS total_employees,
    SUM(salary) AS total_salary,
    ROUND(AVG(salary), 2) AS avg_salary,
    MIN(salary) AS min_salary,
    MAX(salary) AS max_salary
FROM employees;


-- ============================================================================
-- 🔹 SECTION 2: GROUP BY
-- ============================================================================

-- Group by single column
SELECT 
    department,
    COUNT(*) AS employee_count
FROM employees
GROUP BY department;

-- Group by with multiple aggregations
SELECT 
    department,
    COUNT(*) AS employee_count,
    SUM(salary) AS total_salary,
    ROUND(AVG(salary), 2) AS avg_salary,
    MIN(salary) AS min_salary,
    MAX(salary) AS max_salary
FROM employees
GROUP BY department
ORDER BY avg_salary DESC;

-- Group by multiple columns
SELECT 
    department,
    city,
    COUNT(*) AS employee_count,
    AVG(salary) AS avg_salary
FROM employees
GROUP BY department, city
ORDER BY department, city;

-- Group by with calculation
SELECT 
    department,
    COUNT(*) AS employee_count,
    SUM(salary) AS total_salary,
    ROUND(SUM(salary) * 100.0 / (SELECT SUM(salary) FROM employees), 2) AS salary_percentage
FROM employees
GROUP BY department
ORDER BY salary_percentage DESC;


-- ============================================================================
-- 🔹 SECTION 3: HAVING - Filtering Groups
-- ============================================================================

-- HAVING filters AFTER grouping (WHERE filters BEFORE)
-- Find departments with more than 5 employees
SELECT 
    department,
    COUNT(*) AS employee_count
FROM employees
GROUP BY department
HAVING COUNT(*) > 5;

-- Find departments with average salary above 50000
SELECT 
    department,
    COUNT(*) AS employee_count,
    ROUND(AVG(salary), 2) AS avg_salary
FROM employees
GROUP BY department
HAVING AVG(salary) > 50000
ORDER BY avg_salary DESC;

-- Combine WHERE and HAVING
-- Find IT and Sales departments with more than 3 high earners
SELECT 
    department,
    COUNT(*) AS high_earners
FROM employees
WHERE salary > 60000  -- Filter rows first
GROUP BY department
HAVING COUNT(*) > 3   -- Then filter groups
ORDER BY high_earners DESC;


-- ============================================================================
-- 🔹 SECTION 4: GROUP BY with DATE Functions
-- ============================================================================

-- Sales by month
SELECT 
    YEAR(order_date) AS year,
    MONTH(order_date) AS month,
    COUNT(*) AS order_count,
    SUM(amount) AS total_revenue
FROM orders
GROUP BY YEAR(order_date), MONTH(order_date)
ORDER BY year, month;

-- Sales by day of week
SELECT 
    DAYNAME(order_date) AS day_name,
    COUNT(*) AS order_count,
    SUM(amount) AS total_revenue
FROM orders
GROUP BY DAYNAME(order_date)
ORDER BY FIELD(day_name, 'Monday', 'Tuesday', 'Wednesday', 
               'Thursday', 'Friday', 'Saturday', 'Sunday');

-- Quarterly analysis
SELECT 
    YEAR(order_date) AS year,
    QUARTER(order_date) AS quarter,
    SUM(amount) AS revenue,
    COUNT(DISTINCT customer_id) AS unique_customers
FROM orders
GROUP BY YEAR(order_date), QUARTER(order_date)
ORDER BY year, quarter;


-- ============================================================================
-- 🔹 SECTION 5: CONDITIONAL AGGREGATION
-- ============================================================================

-- Count with conditions using CASE
SELECT 
    department,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN salary > 60000 THEN 1 ELSE 0 END) AS high_earners,
    SUM(CASE WHEN salary <= 60000 THEN 1 ELSE 0 END) AS regular_earners,
    ROUND(AVG(CASE WHEN gender = 'Male' THEN salary END), 2) AS male_avg_salary,
    ROUND(AVG(CASE WHEN gender = 'Female' THEN salary END), 2) AS female_avg_salary
FROM employees
GROUP BY department;

-- Pivot-style report using CASE
SELECT 
    department,
    SUM(CASE WHEN QUARTER(join_date) = 1 THEN 1 ELSE 0 END) AS Q1_hires,
    SUM(CASE WHEN QUARTER(join_date) = 2 THEN 1 ELSE 0 END) AS Q2_hires,
    SUM(CASE WHEN QUARTER(join_date) = 3 THEN 1 ELSE 0 END) AS Q3_hires,
    SUM(CASE WHEN QUARTER(join_date) = 4 THEN 1 ELSE 0 END) AS Q4_hires,
    COUNT(*) AS total_hires
FROM employees
WHERE YEAR(join_date) = 2024
GROUP BY department;


-- ============================================================================
-- 🔹 SECTION 6: ROLLUP AND CUBE (Subtotals)
-- ============================================================================

-- ROLLUP - Adds subtotals and grand total
SELECT 
    COALESCE(department, 'TOTAL') AS department,
    COALESCE(city, 'Subtotal') AS city,
    COUNT(*) AS employee_count,
    SUM(salary) AS total_salary
FROM employees
GROUP BY department, city WITH ROLLUP;

-- Simpler ROLLUP example
SELECT 
    COALESCE(department, '*** GRAND TOTAL ***') AS department,
    COUNT(*) AS employee_count,
    SUM(salary) AS total_salary,
    ROUND(AVG(salary), 2) AS avg_salary
FROM employees
GROUP BY department WITH ROLLUP;


-- ============================================================================
-- 🔹 SECTION 7: WINDOW FUNCTIONS (Advanced)
-- ============================================================================

-- Running total
SELECT 
    order_date,
    amount,
    SUM(amount) OVER (ORDER BY order_date) AS running_total
FROM orders;

-- Rank employees by salary within department
SELECT 
    name,
    department,
    salary,
    RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS dept_rank,
    RANK() OVER (ORDER BY salary DESC) AS overall_rank
FROM employees;

-- Row number
SELECT 
    ROW_NUMBER() OVER (ORDER BY salary DESC) AS row_num,
    name,
    department,
    salary
FROM employees;

-- DENSE_RANK (no gaps in ranking)
SELECT 
    name,
    salary,
    RANK() OVER (ORDER BY salary DESC) AS rank_with_gaps,
    DENSE_RANK() OVER (ORDER BY salary DESC) AS rank_no_gaps
FROM employees;

-- Percentile
SELECT 
    name,
    salary,
    PERCENT_RANK() OVER (ORDER BY salary) AS percentile
FROM employees;

-- Compare with previous/next row
SELECT 
    order_date,
    amount,
    LAG(amount, 1) OVER (ORDER BY order_date) AS prev_day_amount,
    LEAD(amount, 1) OVER (ORDER BY order_date) AS next_day_amount,
    amount - LAG(amount, 1) OVER (ORDER BY order_date) AS day_over_day_change
FROM orders;


-- ============================================================================
-- 🔹 SECTION 8: PRACTICAL EXAMPLES
-- ============================================================================

-- Example 1: Sales Analysis Report
SELECT 
    p.category,
    COUNT(DISTINCT o.customer_id) AS unique_customers,
    COUNT(*) AS total_orders,
    SUM(oi.quantity) AS units_sold,
    SUM(oi.quantity * p.price) AS revenue,
    ROUND(AVG(oi.quantity * p.price), 2) AS avg_order_value
FROM orders o
JOIN order_items oi ON o.id = oi.order_id
JOIN products p ON oi.product_id = p.id
WHERE o.order_date >= '2024-01-01'
GROUP BY p.category
HAVING SUM(oi.quantity * p.price) > 100000
ORDER BY revenue DESC;

-- Example 2: Employee Statistics by Department and Experience
SELECT 
    department,
    CASE 
        WHEN experience < 2 THEN 'Junior'
        WHEN experience < 5 THEN 'Mid-Level'
        ELSE 'Senior'
    END AS experience_level,
    COUNT(*) AS employee_count,
    ROUND(AVG(salary), 2) AS avg_salary,
    ROUND(AVG(rating), 2) AS avg_rating
FROM employees
GROUP BY department, 
    CASE 
        WHEN experience < 2 THEN 'Junior'
        WHEN experience < 5 THEN 'Mid-Level'
        ELSE 'Senior'
    END
ORDER BY department, experience_level;

-- Example 3: Month-over-Month Growth
WITH monthly_sales AS (
    SELECT 
        DATE_FORMAT(order_date, '%Y-%m') AS month,
        SUM(amount) AS revenue
    FROM orders
    GROUP BY DATE_FORMAT(order_date, '%Y-%m')
)
SELECT 
    month,
    revenue,
    LAG(revenue) OVER (ORDER BY month) AS prev_month,
    ROUND((revenue - LAG(revenue) OVER (ORDER BY month)) / 
          LAG(revenue) OVER (ORDER BY month) * 100, 2) AS growth_percent
FROM monthly_sales;


-- ============================================================================
-- 📋 AGGREGATION REFERENCE
-- ============================================================================

/*
╔═══════════════════════════════════════════════════════════════════════════╗
║ FUNCTION        │ DESCRIPTION                     │ EXAMPLE              ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ COUNT(*)        │ Count all rows                  │ Count employees      ║
║ COUNT(column)   │ Count non-NULL values           │ Count emails         ║
║ COUNT(DISTINCT) │ Count unique values             │ Unique departments   ║
║ SUM(column)     │ Total of numeric column         │ Total salary         ║
║ AVG(column)     │ Average of numeric column       │ Average rating       ║
║ MIN(column)     │ Minimum value                   │ Lowest price         ║
║ MAX(column)     │ Maximum value                   │ Highest score        ║
╚═══════════════════════════════════════════════════════════════════════════╝

GROUP BY vs HAVING:
- GROUP BY: Groups rows for aggregation
- HAVING: Filters groups (after GROUP BY)
- WHERE: Filters rows (before GROUP BY)
*/


-- ============================================================================
-- 💡 PRACTICE EXERCISES
-- ============================================================================

/*
Exercise 1: Calculate for each department:
   - Total employees
   - Average salary (rounded to 2 decimals)
   - Highest and lowest salary
   - Salary range (max - min)

Exercise 2: Find departments where:
   - Average salary is above company average
   - At least 3 employees work
   - Total salary expense exceeds 200000

Exercise 3: Create a monthly sales report showing:
   - Total orders
   - Total revenue
   - Average order value
   - Month-over-month growth percentage

Exercise 4: Rank employees:
   - By salary within each department
   - Show top 3 earners per department
   - Calculate percentile for each employee
*/
