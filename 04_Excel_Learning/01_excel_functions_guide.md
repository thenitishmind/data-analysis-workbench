# 📊 Excel Functions Guide for Data Analysts
## Complete Reference with Examples

---

## 🎯 What is Excel and Why Learn It?

**Excel** is a spreadsheet software by Microsoft that helps you:
- **Organize data** in rows and columns
- **Perform calculations** using formulas
- **Create charts** to visualize data
- **Analyze patterns** in your data

**As a Data Analyst, you'll use Excel for:**
- Quick data exploration
- Creating reports
- Basic analysis
- Sharing insights with non-technical people

---

## 📋 Table of Contents

1. [Basic Functions](#1-basic-functions)
2. [Lookup Functions](#2-lookup-functions)
3. [Text Functions](#3-text-functions)
4. [Date Functions](#4-date-functions)
5. [Logical Functions](#5-logical-functions)
6. [Statistical Functions](#6-statistical-functions)
7. [Data Analysis Functions](#7-data-analysis-functions)
8. [Keyboard Shortcuts](#8-keyboard-shortcuts)

---

## 1. Basic Functions

### 📌 SUM - Add Numbers
```
=SUM(A1:A10)          → Adds all values from A1 to A10
=SUM(A1, B1, C1)      → Adds values in A1, B1, and C1
=SUM(A:A)             → Adds entire column A
```
**Example:** Sales total = `=SUM(B2:B100)`

### 📌 AVERAGE - Calculate Mean
```
=AVERAGE(A1:A10)      → Average of A1 to A10
=AVERAGEIF(A:A,">50") → Average of values greater than 50
```
**Example:** Average salary = `=AVERAGE(C2:C50)`

### 📌 COUNT / COUNTA - Count Cells
```
=COUNT(A1:A10)        → Count cells with numbers
=COUNTA(A1:A10)       → Count non-empty cells
=COUNTBLANK(A1:A10)   → Count empty cells
```
**Example:** Number of orders = `=COUNTA(A2:A100)`

### 📌 MIN / MAX - Find Extremes
```
=MIN(A1:A10)          → Smallest value
=MAX(A1:A10)          → Largest value
```
**Example:** Highest sale = `=MAX(D2:D500)`

---

## 2. Lookup Functions

### 📌 VLOOKUP - Vertical Lookup
**Syntax:** `=VLOOKUP(lookup_value, table_array, col_index, [range_lookup])`

```
=VLOOKUP(A2, $E$2:$G$100, 2, FALSE)
```
- `A2` → Value to search for
- `$E$2:$G$100` → Table to search in
- `2` → Return value from 2nd column
- `FALSE` → Exact match (always use FALSE!)

**Example:** Find employee name by ID:
```
=VLOOKUP(E5, $A$2:$D$100, 2, FALSE)
```

### 📌 XLOOKUP (Excel 365) - Better Lookup
**Syntax:** `=XLOOKUP(lookup_value, lookup_array, return_array)`

```
=XLOOKUP(A2, $B$2:$B$100, $D$2:$D$100)
```
**Advantages over VLOOKUP:**
- Can look left
- Simpler syntax
- Better error handling

### 📌 INDEX + MATCH - Professional Lookup
**Syntax:** `=INDEX(return_range, MATCH(lookup_value, lookup_range, 0))`

```
=INDEX($C$2:$C$100, MATCH(A2, $A$2:$A$100, 0))
```
**Why use this?**
- More flexible than VLOOKUP
- Can look in any direction
- Better performance on large data

### 📌 HLOOKUP - Horizontal Lookup
```
=HLOOKUP(A1, $A$1:$Z$5, 3, FALSE)
```
Use when data is arranged horizontally.

---

## 3. Text Functions

### 📌 LEFT / RIGHT / MID - Extract Text
```
=LEFT(A1, 5)          → First 5 characters
=RIGHT(A1, 3)         → Last 3 characters
=MID(A1, 3, 4)        → 4 characters starting from position 3
```
**Example:** Extract area code from phone:
```
=LEFT(A2, 3)          → Gets "987" from "9876543210"
```

### 📌 CONCATENATE / CONCAT - Join Text
```
=CONCATENATE(A1, " ", B1)  → Join with space
=A1 & " " & B1             → Same result using &
=CONCAT(A1:C1)             → Join range (Excel 365)
```
**Example:** Full name = `=A2 & " " & B2`

### 📌 TEXTJOIN - Join with Delimiter
```
=TEXTJOIN(", ", TRUE, A1:E1)
```
- `", "` → Delimiter (comma + space)
- `TRUE` → Ignore empty cells
- `A1:E1` → Range to join

### 📌 UPPER / LOWER / PROPER - Change Case
```
=UPPER(A1)            → "HELLO WORLD"
=LOWER(A1)            → "hello world"
=PROPER(A1)           → "Hello World"
```

### 📌 TRIM / CLEAN - Clean Text
```
=TRIM(A1)             → Remove extra spaces
=CLEAN(A1)            → Remove non-printable characters
```

### 📌 LEN - Count Characters
```
=LEN(A1)              → Length of text
=LEN(TRIM(A1))        → Length without extra spaces
```

### 📌 FIND / SEARCH - Locate Text
```
=FIND("@", A1)        → Position of @ (case-sensitive)
=SEARCH("text", A1)   → Position of text (case-insensitive)
```

### 📌 SUBSTITUTE / REPLACE
```
=SUBSTITUTE(A1, "old", "new")  → Replace text
=REPLACE(A1, 3, 2, "XX")       → Replace by position
```

---

## 4. Date Functions

### 📌 TODAY / NOW
```
=TODAY()              → Current date
=NOW()                → Current date and time
```

### 📌 DATE - Create Date
```
=DATE(2024, 12, 25)   → December 25, 2024
```

### 📌 YEAR / MONTH / DAY - Extract Parts
```
=YEAR(A1)             → 2024
=MONTH(A1)            → 12
=DAY(A1)              → 25
```

### 📌 WEEKDAY - Day of Week
```
=WEEKDAY(A1)          → 1 (Sunday) to 7 (Saturday)
=WEEKDAY(A1, 2)       → 1 (Monday) to 7 (Sunday)
```

### 📌 EOMONTH - End of Month
```
=EOMONTH(A1, 0)       → End of current month
=EOMONTH(A1, 1)       → End of next month
=EOMONTH(A1, -1)      → End of previous month
```

### 📌 DATEDIF - Date Difference
```
=DATEDIF(A1, B1, "D")  → Days between dates
=DATEDIF(A1, B1, "M")  → Months between dates
=DATEDIF(A1, B1, "Y")  → Years between dates
```

### 📌 NETWORKDAYS - Working Days
```
=NETWORKDAYS(A1, B1)   → Working days (excludes weekends)
```

### 📌 TEXT - Format Dates
```
=TEXT(A1, "MMMM YYYY")     → "January 2024"
=TEXT(A1, "DD-MMM-YY")     → "15-Jan-24"
=TEXT(A1, "dddd")          → "Monday"
```

---

## 5. Logical Functions

### 📌 IF - Conditional Logic
**Syntax:** `=IF(condition, value_if_true, value_if_false)`

```
=IF(A1>100, "High", "Low")
=IF(A1>=60, "Pass", "Fail")
```

### 📌 Nested IF
```
=IF(A1>=90, "A", IF(A1>=80, "B", IF(A1>=70, "C", "D")))
```

### 📌 IFS (Excel 365) - Multiple Conditions
```
=IFS(A1>=90, "A", A1>=80, "B", A1>=70, "C", TRUE, "D")
```

### 📌 AND / OR - Combine Conditions
```
=IF(AND(A1>50, B1>50), "Both Pass", "Fail")
=IF(OR(A1>50, B1>50), "At least one Pass", "Both Fail")
```

### 📌 IFERROR - Handle Errors
```
=IFERROR(A1/B1, 0)              → Returns 0 if error
=IFERROR(VLOOKUP(...), "Not Found")  → Custom error message
```

### 📌 ISBLANK / ISNUMBER / ISTEXT
```
=ISBLANK(A1)          → TRUE if cell is empty
=ISNUMBER(A1)         → TRUE if cell contains number
=ISTEXT(A1)           → TRUE if cell contains text
```

---

## 6. Statistical Functions

### 📌 COUNTIF / COUNTIFS
```
=COUNTIF(A:A, "Sales")           → Count "Sales"
=COUNTIF(B:B, ">1000")           → Count values > 1000
=COUNTIFS(A:A, "Sales", B:B, ">1000")  → Multiple conditions
```

### 📌 SUMIF / SUMIFS
```
=SUMIF(A:A, "Sales", B:B)        → Sum B where A = "Sales"
=SUMIFS(C:C, A:A, "Sales", B:B, ">1000")  → Multiple conditions
```

### 📌 AVERAGEIF / AVERAGEIFS
```
=AVERAGEIF(A:A, "Sales", B:B)
=AVERAGEIFS(C:C, A:A, "Sales", B:B, ">1000")
```

### 📌 MEDIAN - Middle Value
```
=MEDIAN(A1:A100)      → Middle value when sorted
```

### 📌 MODE - Most Frequent
```
=MODE(A1:A100)        → Most common value
=MODE.MULT(A1:A100)   → Multiple modes (array formula)
```

### 📌 STDEV - Standard Deviation
```
=STDEV(A1:A100)       → Sample standard deviation
=STDEV.P(A1:A100)     → Population standard deviation
```

### 📌 PERCENTILE - Calculate Percentile
```
=PERCENTILE(A1:A100, 0.9)   → 90th percentile
=PERCENTILE(A1:A100, 0.5)   → Same as median
```

### 📌 RANK - Position in List
```
=RANK(A1, $A$1:$A$100)       → Rank (1 = highest)
=RANK(A1, $A$1:$A$100, 1)    → Rank (1 = lowest)
```

---

## 7. Data Analysis Functions

### 📌 UNIQUE (Excel 365)
```
=UNIQUE(A2:A100)      → List of unique values
```

### 📌 SORT (Excel 365)
```
=SORT(A2:B100, 2, -1)  → Sort by column 2, descending
```

### 📌 FILTER (Excel 365)
```
=FILTER(A2:D100, B2:B100>1000)  → Filter where B > 1000
```

### 📌 LARGE / SMALL
```
=LARGE(A:A, 1)        → Largest value (same as MAX)
=LARGE(A:A, 3)        → 3rd largest value
=SMALL(A:A, 2)        → 2nd smallest value
```

### 📌 FREQUENCY - Distribution
```
=FREQUENCY(data_array, bins_array)
```
Returns how many values fall into each bin.

### 📌 CORREL - Correlation
```
=CORREL(A1:A100, B1:B100)  → Correlation coefficient (-1 to 1)
```

---

## 8. Keyboard Shortcuts

### 📌 Essential Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl + C` | Copy |
| `Ctrl + V` | Paste |
| `Ctrl + Z` | Undo |
| `Ctrl + Y` | Redo |
| `Ctrl + S` | Save |
| `Ctrl + F` | Find |
| `Ctrl + H` | Find & Replace |

### 📌 Navigation Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl + Home` | Go to cell A1 |
| `Ctrl + End` | Go to last used cell |
| `Ctrl + Arrow` | Jump to edge of data |
| `Ctrl + Page Up/Down` | Switch sheets |

### 📌 Selection Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl + Shift + End` | Select to last cell |
| `Ctrl + Space` | Select entire column |
| `Shift + Space` | Select entire row |
| `Ctrl + A` | Select all |

### 📌 Formatting Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl + B` | Bold |
| `Ctrl + I` | Italic |
| `Ctrl + U` | Underline |
| `Ctrl + 1` | Format cells dialog |
| `Alt + H + H` | Fill color |

### 📌 Formula Shortcuts

| Shortcut | Action |
|----------|--------|
| `F2` | Edit cell |
| `F4` | Toggle absolute reference ($) |
| `Ctrl + ~` | Show formulas |
| `Alt + =` | Auto SUM |
| `Ctrl + Shift + Enter` | Array formula |

---

## 📝 Formula Writing Best Practices

### ✅ DO:
1. **Use absolute references ($)** when copying formulas: `$A$1`
2. **Name ranges** for better readability: `=SUM(Sales_Data)`
3. **Use IFERROR** to handle errors gracefully
4. **Add comments** for complex formulas
5. **Test formulas** with sample data first

### ❌ DON'T:
1. Don't hardcode values in formulas
2. Don't create extremely nested formulas (split them)
3. Don't mix different data types in columns
4. Don't leave error values (#N/A, #REF!) in reports

---

## 💡 Common Data Analyst Tasks in Excel

### Task 1: Clean Data
```
=TRIM(PROPER(A1))     → Clean and format names
=IFERROR(VALUE(A1),0) → Convert text to number
```

### Task 2: Calculate Percentage
```
=A1/SUM($A$1:$A$10)   → Percentage of total
```

### Task 3: Year-over-Year Growth
```
=(B2-B1)/B1           → Growth rate
=TEXT((B2-B1)/B1,"0.0%")  → Formatted as percentage
```

### Task 4: Running Total
```
=SUM($B$2:B2)         → Running sum
```

### Task 5: Conditional Formatting Formula
```
=A1>AVERAGE($A$1:$A$100)  → Highlight above average
```

---

## 🎓 Practice Exercises

1. **Exercise 1:** Create a sales report with SUMIF for each product category
2. **Exercise 2:** Use VLOOKUP to match customer names with their order IDs
3. **Exercise 3:** Calculate average order value by region using AVERAGEIF
4. **Exercise 4:** Create a grading system using nested IF
5. **Exercise 5:** Use COUNTIFS to count orders by status and month

---

**Next Step:** Learn Pivot Tables → See `02_pivot_tables_guide.md`
