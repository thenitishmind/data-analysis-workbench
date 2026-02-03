/*
=============================================================================
📚 SQL LEARNING - LESSON 1: BASIC QUERIES
=============================================================================
Author: Data Analyst Learning Project
Purpose: Learn fundamental SQL queries

🎯 What you will learn:
   - SELECT statements
   - WHERE clause (filtering)
   - ORDER BY (sorting)
   - LIMIT (limiting results)
   - DISTINCT (unique values)

📌 How to Practice:
   - Use SQLite (built into Python) OR
   - Use MySQL Workbench OR
   - Use online SQL editors like: https://sqliteonline.com/
=============================================================================
*/

-- ============================================================================
-- 🔹 SECTION 1: SELECT - Retrieving Data
-- ============================================================================

-- Select all columns from a table
SELECT * FROM employees;

-- Select specific columns
SELECT name, department, salary 
FROM employees;

-- Select with alias (rename columns in output)
SELECT 
    name AS employee_name,
    department AS dept,
    salary AS monthly_salary,
    salary * 12 AS annual_salary
FROM employees;


-- ============================================================================
-- 🔹 SECTION 2: WHERE - Filtering Data
-- ============================================================================

-- Filter by exact value
SELECT * FROM employees 
WHERE department = 'IT';

-- Filter by numeric comparison
SELECT * FROM employees 
WHERE salary > 50000;

SELECT * FROM employees 
WHERE salary >= 40000 AND salary <= 60000;

-- Between (inclusive range)
SELECT * FROM employees 
WHERE salary BETWEEN 40000 AND 60000;

-- Multiple conditions with AND
SELECT * FROM employees 
WHERE department = 'IT' 
  AND salary > 50000;

-- Multiple conditions with OR
SELECT * FROM employees 
WHERE department = 'IT' 
   OR department = 'HR';

-- NOT condition
SELECT * FROM employees 
WHERE department != 'IT';

SELECT * FROM employees 
WHERE NOT department = 'IT';

-- IN - match any value in list
SELECT * FROM employees 
WHERE department IN ('IT', 'HR', 'Sales');

-- NOT IN
SELECT * FROM employees 
WHERE department NOT IN ('IT', 'HR');

-- NULL values
SELECT * FROM employees 
WHERE manager_id IS NULL;

SELECT * FROM employees 
WHERE email IS NOT NULL;


-- ============================================================================
-- 🔹 SECTION 3: LIKE - Pattern Matching
-- ============================================================================

-- Names starting with 'A'
SELECT * FROM employees 
WHERE name LIKE 'A%';

-- Names ending with 'a'
SELECT * FROM employees 
WHERE name LIKE '%a';

-- Names containing 'kumar'
SELECT * FROM employees 
WHERE name LIKE '%kumar%';

-- Exactly 5 characters (underscore = single character)
SELECT * FROM employees 
WHERE name LIKE '_____';

-- Second character is 'a'
SELECT * FROM employees 
WHERE name LIKE '_a%';

-- Email from specific domain
SELECT * FROM employees 
WHERE email LIKE '%@gmail.com';


-- ============================================================================
-- 🔹 SECTION 4: ORDER BY - Sorting Results
-- ============================================================================

-- Sort by salary (ascending - default)
SELECT * FROM employees 
ORDER BY salary;

-- Sort by salary descending (highest first)
SELECT * FROM employees 
ORDER BY salary DESC;

-- Sort by multiple columns
SELECT * FROM employees 
ORDER BY department ASC, salary DESC;

-- Sort by column position (1 = first column)
SELECT name, department, salary 
FROM employees 
ORDER BY 3 DESC;  -- Sort by salary


-- ============================================================================
-- 🔹 SECTION 5: LIMIT - Limiting Results
-- ============================================================================

-- Get first 10 rows
SELECT * FROM employees 
LIMIT 10;

-- Get top 5 highest paid employees
SELECT * FROM employees 
ORDER BY salary DESC 
LIMIT 5;

-- Pagination (skip first 10, get next 10)
SELECT * FROM employees 
LIMIT 10 OFFSET 10;

-- Alternative syntax for pagination
SELECT * FROM employees 
LIMIT 10, 10;  -- Skip 10, get 10 (MySQL syntax)


-- ============================================================================
-- 🔹 SECTION 6: DISTINCT - Unique Values
-- ============================================================================

-- Get unique departments
SELECT DISTINCT department 
FROM employees;

-- Get unique combinations
SELECT DISTINCT department, city 
FROM employees;

-- Count unique values
SELECT COUNT(DISTINCT department) AS unique_departments 
FROM employees;


-- ============================================================================
-- 🔹 SECTION 7: PRACTICAL EXAMPLES
-- ============================================================================

-- Example 1: Find IT employees earning above average
SELECT 
    name,
    department,
    salary
FROM employees
WHERE department = 'IT'
  AND salary > (SELECT AVG(salary) FROM employees)
ORDER BY salary DESC;

-- Example 2: Find employees without email in Mumbai
SELECT name, city, email
FROM employees
WHERE email IS NULL
  AND city = 'Mumbai';

-- Example 3: Search employees by name pattern
SELECT *
FROM employees
WHERE name LIKE 'R%'
  AND department IN ('IT', 'Sales')
ORDER BY name;

-- Example 4: Top 10 highest paid in each department
SELECT *
FROM employees
WHERE department = 'IT'
ORDER BY salary DESC
LIMIT 10;


-- ============================================================================
-- 💡 PRACTICE EXERCISES
-- ============================================================================

/*
Exercise 1: Write queries to:
   - Find all employees in the Sales department
   - Find employees with salary between 40000 and 70000
   - Find employees whose name starts with 'S'

Exercise 2: Write queries to:
   - List unique cities where employees work
   - Find top 3 highest paid employees
   - Find employees not in IT or HR departments

Exercise 3: Write queries to:
   - Find employees with 'sharma' in their name
   - Sort employees by department then by name
   - Find employees without a manager (NULL check)
*/
