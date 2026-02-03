"""
=============================================================================
📊 STATISTICS BASICS FOR DATA ANALYSTS
=============================================================================
Author: Data Analyst Learning Project
Purpose: Learn essential statistics concepts with Python examples

🎯 What you will learn:
   - Descriptive statistics
   - Probability concepts
   - Distributions
   - Hypothesis testing
   - Correlation and regression
=============================================================================
"""

# ============================================================================
# 📦 IMPORT LIBRARIES
# ============================================================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# Set style
plt.style.use('seaborn-v0_8-whitegrid')
np.random.seed(42)


# ============================================================================
# 📊 SECTION 1: MEASURES OF CENTRAL TENDENCY
# ============================================================================
"""
Central tendency tells us about the "center" of our data.
Three main measures: Mean, Median, Mode
"""

print("="*60)
print("📊 SECTION 1: MEASURES OF CENTRAL TENDENCY")
print("="*60)

# Sample data: Monthly salaries
salaries = [35000, 42000, 45000, 48000, 50000, 52000, 55000, 60000, 75000, 150000]

# --------------------------------
# 1.1 MEAN (Average)
# --------------------------------
"""
Mean = Sum of all values / Number of values
- Most commonly used measure
- Sensitive to outliers (extreme values)
"""
mean_salary = np.mean(salaries)
print(f"\n📌 MEAN")
print(f"   Salaries: {salaries}")
print(f"   Mean = {mean_salary:,.0f}")
print(f"   Formula: Sum({sum(salaries)}) / Count({len(salaries)}) = {mean_salary:,.0f}")

# --------------------------------
# 1.2 MEDIAN (Middle Value)
# --------------------------------
"""
Median = Middle value when data is sorted
- Not affected by outliers
- Better for skewed data
"""
median_salary = np.median(salaries)
print(f"\n📌 MEDIAN")
print(f"   Sorted: {sorted(salaries)}")
print(f"   Median = {median_salary:,.0f}")
print(f"   (Middle of 50000 and 52000)")

# --------------------------------
# 1.3 MODE (Most Frequent)
# --------------------------------
"""
Mode = Most frequently occurring value
- Can have multiple modes
- Useful for categorical data
"""
# Data with repeated values
ages = [25, 28, 28, 30, 30, 30, 32, 35, 35, 40]
mode_age = stats.mode(ages, keepdims=True)
print(f"\n📌 MODE")
print(f"   Ages: {ages}")
print(f"   Mode = {mode_age.mode[0]} (appears {mode_age.count[0]} times)")

# --------------------------------
# 1.4 COMPARISON
# --------------------------------
print(f"\n📌 COMPARING MEAN vs MEDIAN")
print(f"   Mean: ₹{mean_salary:,.0f}")
print(f"   Median: ₹{median_salary:,.0f}")
print(f"   Difference: ₹{mean_salary - median_salary:,.0f}")
print(f"   → The outlier (150000) pulls the mean up!")
print(f"   → Median is more representative of typical salary")


# ============================================================================
# 📊 SECTION 2: MEASURES OF SPREAD/DISPERSION
# ============================================================================
"""
Spread tells us how "spread out" our data is.
Main measures: Range, Variance, Standard Deviation, IQR
"""

print("\n" + "="*60)
print("📊 SECTION 2: MEASURES OF SPREAD")
print("="*60)

# Sample data
test_scores = [65, 70, 72, 75, 78, 80, 82, 85, 88, 90]

# --------------------------------
# 2.1 RANGE
# --------------------------------
"""
Range = Maximum - Minimum
- Simplest measure of spread
- Very sensitive to outliers
"""
data_range = max(test_scores) - min(test_scores)
print(f"\n📌 RANGE")
print(f"   Range = {max(test_scores)} - {min(test_scores)} = {data_range}")

# --------------------------------
# 2.2 VARIANCE
# --------------------------------
"""
Variance = Average of squared differences from mean
- Measures how far data points are from mean
- Units are squared (hard to interpret)
"""
variance = np.var(test_scores, ddof=1)  # ddof=1 for sample variance
print(f"\n📌 VARIANCE")
print(f"   Variance = {variance:.2f}")

# --------------------------------
# 2.3 STANDARD DEVIATION
# --------------------------------
"""
Standard Deviation = Square root of variance
- Most commonly used measure of spread
- Same units as original data
"""
std_dev = np.std(test_scores, ddof=1)
print(f"\n📌 STANDARD DEVIATION")
print(f"   Std Dev = {std_dev:.2f}")
print(f"   Interpretation: Most scores are within {std_dev:.1f} points of mean ({np.mean(test_scores):.1f})")

# --------------------------------
# 2.4 INTERQUARTILE RANGE (IQR)
# --------------------------------
"""
IQR = Q3 - Q1
- Range of middle 50% of data
- Not affected by outliers
"""
Q1 = np.percentile(test_scores, 25)
Q3 = np.percentile(test_scores, 75)
IQR = Q3 - Q1
print(f"\n📌 INTERQUARTILE RANGE (IQR)")
print(f"   Q1 (25th percentile) = {Q1}")
print(f"   Q3 (75th percentile) = {Q3}")
print(f"   IQR = Q3 - Q1 = {IQR}")


# ============================================================================
# 📊 SECTION 3: PERCENTILES AND QUARTILES
# ============================================================================

print("\n" + "="*60)
print("📊 SECTION 3: PERCENTILES AND QUARTILES")
print("="*60)

data = np.random.normal(100, 15, 1000)  # 1000 IQ scores

print("\n📌 PERCENTILES")
for p in [10, 25, 50, 75, 90, 95, 99]:
    value = np.percentile(data, p)
    print(f"   {p}th percentile: {value:.2f}")

print("\n📌 INTERPRETATION")
print("   - 25th percentile (Q1): 25% of data is below this value")
print("   - 50th percentile (Q2/Median): Half of data is above/below")
print("   - 75th percentile (Q3): 75% of data is below this value")


# ============================================================================
# 📊 SECTION 4: PROBABILITY DISTRIBUTIONS
# ============================================================================

print("\n" + "="*60)
print("📊 SECTION 4: PROBABILITY DISTRIBUTIONS")
print("="*60)

# --------------------------------
# 4.1 NORMAL DISTRIBUTION
# --------------------------------
"""
Normal Distribution (Gaussian/Bell Curve)
- Most important distribution in statistics
- Symmetric around mean
- 68-95-99.7 rule
"""
print("\n📌 NORMAL DISTRIBUTION")
print("   68% of data within 1 standard deviation of mean")
print("   95% of data within 2 standard deviations of mean")
print("   99.7% of data within 3 standard deviations of mean")

# Generate normal data
normal_data = np.random.normal(loc=100, scale=15, size=10000)

# Verify 68-95-99.7 rule
mean = np.mean(normal_data)
std = np.std(normal_data)
within_1_std = np.sum((normal_data >= mean - std) & (normal_data <= mean + std)) / len(normal_data) * 100
within_2_std = np.sum((normal_data >= mean - 2*std) & (normal_data <= mean + 2*std)) / len(normal_data) * 100
within_3_std = np.sum((normal_data >= mean - 3*std) & (normal_data <= mean + 3*std)) / len(normal_data) * 100

print(f"\n   Verification with our data:")
print(f"   Within 1 std: {within_1_std:.1f}% (expected 68%)")
print(f"   Within 2 std: {within_2_std:.1f}% (expected 95%)")
print(f"   Within 3 std: {within_3_std:.1f}% (expected 99.7%)")

# --------------------------------
# 4.2 OTHER COMMON DISTRIBUTIONS
# --------------------------------
print("\n📌 OTHER DISTRIBUTIONS")
print("""
   - Binomial: Yes/No outcomes (coin flips, pass/fail)
   - Poisson: Count of events in a time period (calls per hour)
   - Exponential: Time between events (time until next customer)
   - Uniform: All outcomes equally likely (dice roll)
""")


# ============================================================================
# 📊 SECTION 5: CORRELATION
# ============================================================================

print("\n" + "="*60)
print("📊 SECTION 5: CORRELATION")
print("="*60)

"""
Correlation measures the relationship between two variables.
Range: -1 to +1
- +1: Perfect positive correlation
- 0: No correlation
- -1: Perfect negative correlation
"""

# Create correlated data
np.random.seed(42)
study_hours = np.random.uniform(1, 10, 50)
exam_scores = 50 + 5 * study_hours + np.random.normal(0, 5, 50)

# Calculate correlation
correlation = np.corrcoef(study_hours, exam_scores)[0, 1]
print(f"\n📌 PEARSON CORRELATION COEFFICIENT")
print(f"   Study Hours vs Exam Scores: r = {correlation:.3f}")

print("\n📌 INTERPRETATION GUIDE")
print("   |r| > 0.7: Strong correlation")
print("   |r| 0.4-0.7: Moderate correlation")
print("   |r| 0.2-0.4: Weak correlation")
print("   |r| < 0.2: Very weak or no correlation")

print(f"\n   Our correlation ({correlation:.3f}) indicates a STRONG POSITIVE relationship")
print("   → More study hours = Higher exam scores")

# Correlation does not imply causation!
print("\n⚠️  IMPORTANT: Correlation ≠ Causation!")
print("   Ice cream sales and drowning deaths are correlated")
print("   → But ice cream doesn't cause drowning (both caused by summer heat)")


# ============================================================================
# 📊 SECTION 6: HYPOTHESIS TESTING
# ============================================================================

print("\n" + "="*60)
print("📊 SECTION 6: HYPOTHESIS TESTING")
print("="*60)

"""
Hypothesis Testing: A method to make decisions using data

Steps:
1. State null hypothesis (H0) and alternative hypothesis (H1)
2. Choose significance level (α, usually 0.05)
3. Calculate test statistic and p-value
4. Make decision based on p-value
"""

print("\n📌 HYPOTHESIS TESTING STEPS")
print("""
   1. H0 (Null Hypothesis): No effect/difference
   2. H1 (Alternative): There IS an effect/difference
   3. α (Alpha): Threshold for decision (usually 0.05)
   4. p-value: Probability of getting our result if H0 is true
   5. Decision: If p-value < α, reject H0
""")

# Example: T-Test (compare two groups)
print("\n📌 EXAMPLE: TWO-SAMPLE T-TEST")
print("   Question: Is there a significant difference in sales between regions?")

# Sample data
region_A_sales = [45000, 48000, 52000, 55000, 58000, 60000, 62000, 65000, 68000, 70000]
region_B_sales = [38000, 42000, 44000, 46000, 48000, 50000, 52000, 54000, 55000, 58000]

t_stat, p_value = stats.ttest_ind(region_A_sales, region_B_sales)

print(f"\n   Region A mean: ₹{np.mean(region_A_sales):,.0f}")
print(f"   Region B mean: ₹{np.mean(region_B_sales):,.0f}")
print(f"   Difference: ₹{np.mean(region_A_sales) - np.mean(region_B_sales):,.0f}")
print(f"\n   T-statistic: {t_stat:.3f}")
print(f"   P-value: {p_value:.4f}")

alpha = 0.05
if p_value < alpha:
    print(f"\n   ✅ Result: p-value ({p_value:.4f}) < α ({alpha})")
    print("   → REJECT H0: There IS a significant difference!")
else:
    print(f"\n   ❌ Result: p-value ({p_value:.4f}) >= α ({alpha})")
    print("   → FAIL TO REJECT H0: No significant difference")

# --------------------------------
# 6.1 Common Statistical Tests
# --------------------------------
print("\n📌 COMMON STATISTICAL TESTS")
print("""
   | Test              | Use Case                              |
   |-------------------|---------------------------------------|
   | T-Test            | Compare means of 2 groups             |
   | ANOVA             | Compare means of 3+ groups            |
   | Chi-Square        | Test relationship of categories       |
   | Z-Test            | Compare proportions                   |
   | Mann-Whitney U    | Non-parametric alternative to T-Test  |
""")


# ============================================================================
# 📊 SECTION 7: REGRESSION
# ============================================================================

print("\n" + "="*60)
print("📊 SECTION 7: SIMPLE LINEAR REGRESSION")
print("="*60)

"""
Linear Regression: Predicting a value based on another variable
Equation: y = mx + b (or y = β0 + β1*x)
- m (β1): Slope (how much y changes for each unit of x)
- b (β0): Y-intercept (value of y when x = 0)
"""

# Use our study hours / exam scores data
from scipy.stats import linregress

slope, intercept, r_value, p_value, std_err = linregress(study_hours, exam_scores)

print(f"\n📌 LINEAR REGRESSION RESULTS")
print(f"   Equation: Exam Score = {intercept:.2f} + {slope:.2f} × Study Hours")
print(f"\n   Interpretation:")
print(f"   - Base score (0 hours): {intercept:.2f}")
print(f"   - Each extra hour: +{slope:.2f} points")
print(f"   - R-squared: {r_value**2:.3f} ({r_value**2*100:.1f}% of variance explained)")

# Make predictions
print(f"\n📌 PREDICTIONS")
for hours in [2, 5, 8]:
    predicted = intercept + slope * hours
    print(f"   {hours} hours of study → Expected score: {predicted:.1f}")


# ============================================================================
# 📊 SECTION 8: Z-SCORE (STANDARDIZATION)
# ============================================================================

print("\n" + "="*60)
print("📊 SECTION 8: Z-SCORE")
print("="*60)

"""
Z-Score = (Value - Mean) / Standard Deviation
- Tells how many standard deviations a value is from the mean
- Allows comparison of values from different distributions
"""

# Calculate z-scores for test scores
test_scores = [65, 70, 72, 75, 78, 80, 82, 85, 88, 95]
mean_score = np.mean(test_scores)
std_score = np.std(test_scores)

print(f"\n📌 Z-SCORE EXAMPLE")
print(f"   Test Scores: {test_scores}")
print(f"   Mean: {mean_score:.2f}, Std Dev: {std_score:.2f}")

print(f"\n   Z-Scores:")
for score in [65, 80, 95]:
    z = (score - mean_score) / std_score
    print(f"   Score {score}: z = {z:.2f}", end="")
    if z < -1:
        print(" (Below average)")
    elif z > 1:
        print(" (Above average)")
    else:
        print(" (Around average)")

print(f"\n📌 INTERPRETATION")
print("   z = 0: Exactly at mean")
print("   z = 1: One std dev above mean")
print("   z = -1: One std dev below mean")
print("   z > 2 or z < -2: Unusual value (outlier candidate)")


# ============================================================================
# 📊 SECTION 9: PRACTICE WITH PANDAS
# ============================================================================

print("\n" + "="*60)
print("📊 SECTION 9: STATISTICS WITH PANDAS")
print("="*60)

# Create sample DataFrame
df = pd.DataFrame({
    'sales': np.random.normal(50000, 15000, 100),
    'customers': np.random.randint(100, 500, 100),
    'satisfaction': np.random.uniform(3.0, 5.0, 100)
})

print("\n📌 DESCRIBE() - Quick Statistics")
print(df.describe())

print("\n📌 CORRELATION MATRIX")
print(df.corr())

print("\n📌 SPECIFIC STATISTICS")
print(f"   Sales Mean: ₹{df['sales'].mean():,.2f}")
print(f"   Sales Median: ₹{df['sales'].median():,.2f}")
print(f"   Sales Std Dev: ₹{df['sales'].std():,.2f}")
print(f"   Sales Skewness: {df['sales'].skew():.3f}")
print(f"   Sales Kurtosis: {df['sales'].kurtosis():.3f}")


# ============================================================================
# 📋 SUMMARY CHEAT SHEET
# ============================================================================

print("\n" + "="*60)
print("📋 STATISTICS CHEAT SHEET")
print("="*60)

print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                        STATISTICS QUICK REFERENCE                          ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ CENTRAL TENDENCY                                                           ║
║   Mean     : np.mean(data)         # Average                              ║
║   Median   : np.median(data)       # Middle value                         ║
║   Mode     : stats.mode(data)      # Most frequent                        ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ SPREAD/DISPERSION                                                          ║
║   Variance : np.var(data)          # Average squared deviation            ║
║   Std Dev  : np.std(data)          # Square root of variance              ║
║   Range    : max - min             # Spread of data                       ║
║   IQR      : Q3 - Q1               # Middle 50%                           ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ CORRELATION & REGRESSION                                                   ║
║   Correlation: np.corrcoef(x, y)   # Relationship strength                ║
║   Regression : linregress(x, y)    # Prediction equation                  ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ HYPOTHESIS TESTING                                                         ║
║   T-Test   : stats.ttest_ind(a, b) # Compare 2 group means               ║
║   Chi-Sq   : stats.chi2_contingency(table)  # Category relationships     ║
║   p < 0.05 : Statistically significant (reject H0)                        ║
╚═══════════════════════════════════════════════════════════════════════════╝
""")

print("\n✅ Statistics basics complete! Practice with real data to master these concepts.")
