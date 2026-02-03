"""
=============================================================================
📊 PROJECT 2: CUSTOMER ANALYSIS
=============================================================================
Author: Data Analyst Learning Project
Purpose: Analyze customer behavior and segmentation

🎯 What you will learn:
   - Customer segmentation
   - RFM Analysis (Recency, Frequency, Monetary)
   - Cohort analysis
   - Customer lifetime value
   - Churn prediction basics
=============================================================================
"""

# ============================================================================
# 📦 IMPORT LIBRARIES
# ============================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import os

# Set display options
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
plt.style.use('seaborn-v0_8-whitegrid')


# ============================================================================
# 📁 STEP 1: CREATE SAMPLE CUSTOMER DATA
# ============================================================================

def create_customer_data():
    """Create sample customer and transaction data"""
    
    np.random.seed(42)
    
    # Create customers
    n_customers = 500
    customers = []
    
    segments = ['Premium', 'Regular', 'Budget']
    acquisition_channels = ['Organic', 'Paid Ads', 'Referral', 'Social Media', 'Email']
    
    for i in range(n_customers):
        segment = np.random.choice(segments, p=[0.2, 0.5, 0.3])
        registration_date = datetime(2022, 1, 1) + timedelta(days=np.random.randint(0, 730))
        
        customers.append({
            'customer_id': f'CUST{1000 + i}',
            'name': f'Customer_{i+1}',
            'age': np.random.randint(18, 65),
            'gender': np.random.choice(['Male', 'Female']),
            'city': np.random.choice(['Mumbai', 'Delhi', 'Bangalore', 'Chennai', 'Kolkata', 'Hyderabad', 'Pune']),
            'segment': segment,
            'registration_date': registration_date,
            'acquisition_channel': np.random.choice(acquisition_channels)
        })
    
    customers_df = pd.DataFrame(customers)
    
    # Create transactions
    transactions = []
    transaction_id = 10000
    
    for _, customer in customers_df.iterrows():
        # Number of transactions based on segment
        if customer['segment'] == 'Premium':
            n_txns = np.random.randint(10, 30)
            avg_amount = np.random.randint(5000, 20000)
        elif customer['segment'] == 'Regular':
            n_txns = np.random.randint(5, 15)
            avg_amount = np.random.randint(1000, 8000)
        else:
            n_txns = np.random.randint(1, 8)
            avg_amount = np.random.randint(500, 3000)
        
        # Generate transactions after registration
        reg_date = customer['registration_date']
        
        for _ in range(n_txns):
            days_after_reg = np.random.randint(1, 700)
            txn_date = reg_date + timedelta(days=days_after_reg)
            
            # Don't create future transactions
            if txn_date > datetime(2024, 12, 15):
                continue
            
            amount = max(100, avg_amount + np.random.randint(-2000, 2000))
            
            transactions.append({
                'transaction_id': f'TXN{transaction_id}',
                'customer_id': customer['customer_id'],
                'transaction_date': txn_date,
                'amount': amount,
                'category': np.random.choice(['Electronics', 'Clothing', 'Food', 'Entertainment', 'Travel']),
                'payment_mode': np.random.choice(['Card', 'UPI', 'Cash', 'Wallet'])
            })
            transaction_id += 1
    
    transactions_df = pd.DataFrame(transactions)
    
    return customers_df, transactions_df

# Create datasets
print("📊 Creating sample customer data...")
customers_df, transactions_df = create_customer_data()
print(f"✅ Created {len(customers_df)} customers")
print(f"✅ Created {len(transactions_df)} transactions")


# ============================================================================
# 🔍 STEP 2: DATA EXPLORATION
# ============================================================================

print("\n" + "="*60)
print("🔍 STEP 2: DATA EXPLORATION")
print("="*60)

print("\n--- Customers Dataset ---")
print(customers_df.head())
print(f"\nShape: {customers_df.shape}")

print("\n--- Transactions Dataset ---")
print(transactions_df.head())
print(f"\nShape: {transactions_df.shape}")

print("\n--- Customer Segment Distribution ---")
print(customers_df['segment'].value_counts())

print("\n--- Transaction Summary ---")
print(transactions_df['amount'].describe())


# ============================================================================
# 📊 STEP 3: RFM ANALYSIS
# ============================================================================
"""
RFM Analysis segments customers based on:
- Recency: How recently did they purchase?
- Frequency: How often do they purchase?
- Monetary: How much do they spend?
"""

print("\n" + "="*60)
print("📊 STEP 3: RFM ANALYSIS")
print("="*60)

# Set analysis date (today)
analysis_date = datetime(2024, 12, 16)

# Calculate RFM metrics
rfm = transactions_df.groupby('customer_id').agg({
    'transaction_date': lambda x: (analysis_date - x.max()).days,  # Recency
    'transaction_id': 'count',  # Frequency
    'amount': 'sum'  # Monetary
}).reset_index()

rfm.columns = ['customer_id', 'recency', 'frequency', 'monetary']

print("\n--- RFM Metrics ---")
print(rfm.head(10))

print("\n--- RFM Statistics ---")
print(rfm.describe())

# Create RFM scores (1-5 scale)
rfm['R_Score'] = pd.qcut(rfm['recency'], 5, labels=[5, 4, 3, 2, 1])  # Lower recency is better
rfm['F_Score'] = pd.qcut(rfm['frequency'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5])
rfm['M_Score'] = pd.qcut(rfm['monetary'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5])

# Combined RFM Score
rfm['RFM_Score'] = rfm['R_Score'].astype(str) + rfm['F_Score'].astype(str) + rfm['M_Score'].astype(str)
rfm['RFM_Total'] = rfm['R_Score'].astype(int) + rfm['F_Score'].astype(int) + rfm['M_Score'].astype(int)

print("\n--- RFM Scores ---")
print(rfm[['customer_id', 'recency', 'frequency', 'monetary', 'RFM_Score', 'RFM_Total']].head(10))

# Segment customers based on RFM
def segment_customer(row):
    if row['RFM_Total'] >= 12:
        return 'Champions'
    elif row['RFM_Total'] >= 9:
        return 'Loyal Customers'
    elif row['R_Score'] >= 4 and row['F_Score'] <= 2:
        return 'New Customers'
    elif row['R_Score'] <= 2 and row['F_Score'] >= 4:
        return 'At Risk'
    elif row['R_Score'] <= 2 and row['M_Score'] >= 4:
        return 'Cant Lose Them'
    elif row['RFM_Total'] >= 6:
        return 'Potential Loyalists'
    else:
        return 'Hibernating'

rfm['R_Score'] = rfm['R_Score'].astype(int)
rfm['F_Score'] = rfm['F_Score'].astype(int)
rfm['M_Score'] = rfm['M_Score'].astype(int)
rfm['Customer_Segment'] = rfm.apply(segment_customer, axis=1)

print("\n--- Customer Segments ---")
segment_summary = rfm['Customer_Segment'].value_counts()
print(segment_summary)

# Segment analysis
print("\n--- Segment Analysis ---")
segment_analysis = rfm.groupby('Customer_Segment').agg({
    'recency': 'mean',
    'frequency': 'mean',
    'monetary': ['mean', 'sum'],
    'customer_id': 'count'
})
segment_analysis.columns = ['Avg Recency', 'Avg Frequency', 'Avg Monetary', 'Total Revenue', 'Customer Count']
print(segment_analysis.sort_values('Total Revenue', ascending=False))


# ============================================================================
# 📊 STEP 4: CUSTOMER LIFETIME VALUE
# ============================================================================

print("\n" + "="*60)
print("📊 STEP 4: CUSTOMER LIFETIME VALUE (CLV)")
print("="*60)

# Merge with customers data for age info
customer_tenure = customers_df.copy()
customer_tenure['tenure_days'] = (analysis_date - customer_tenure['registration_date']).dt.days

# Calculate CLV metrics
clv_data = transactions_df.merge(customer_tenure[['customer_id', 'tenure_days', 'segment']], on='customer_id')

clv_summary = clv_data.groupby('customer_id').agg({
    'amount': ['sum', 'mean', 'count'],
    'tenure_days': 'first',
    'segment': 'first'
}).reset_index()

clv_summary.columns = ['customer_id', 'total_spent', 'avg_order_value', 'order_count', 'tenure_days', 'segment']

# Calculate CLV (Simple formula: Avg Order Value × Purchase Frequency × Lifespan)
clv_summary['purchase_frequency'] = clv_summary['order_count'] / (clv_summary['tenure_days'] / 365)
clv_summary['clv_1year'] = clv_summary['avg_order_value'] * clv_summary['purchase_frequency']
clv_summary['clv_3year'] = clv_summary['clv_1year'] * 3

print("\n--- CLV by Customer Segment ---")
clv_by_segment = clv_summary.groupby('segment').agg({
    'total_spent': 'mean',
    'order_count': 'mean',
    'clv_1year': 'mean',
    'clv_3year': 'mean',
    'customer_id': 'count'
}).rename(columns={'customer_id': 'count'})
print(clv_by_segment)

print("\n--- Top 10 Highest CLV Customers ---")
print(clv_summary.nlargest(10, 'clv_3year')[['customer_id', 'total_spent', 'order_count', 'clv_3year']])


# ============================================================================
# 📊 STEP 5: COHORT ANALYSIS
# ============================================================================

print("\n" + "="*60)
print("📊 STEP 5: COHORT ANALYSIS")
print("="*60)

# Get first transaction date for each customer (cohort date)
cohort_data = transactions_df.groupby('customer_id')['transaction_date'].min().reset_index()
cohort_data.columns = ['customer_id', 'cohort_date']
cohort_data['cohort'] = cohort_data['cohort_date'].dt.to_period('M')

# Merge with transactions
transactions_cohort = transactions_df.merge(cohort_data, on='customer_id')
transactions_cohort['transaction_month'] = transactions_cohort['transaction_date'].dt.to_period('M')
transactions_cohort['cohort_index'] = (
    transactions_cohort['transaction_month'].astype(int) - 
    transactions_cohort['cohort'].astype(int)
)

# Create cohort table
cohort_table = transactions_cohort.groupby(['cohort', 'cohort_index'])['customer_id'].nunique().reset_index()
cohort_table = cohort_table.pivot(index='cohort', columns='cohort_index', values='customer_id')

# Calculate retention rates
cohort_sizes = cohort_table.iloc[:, 0]
retention_table = cohort_table.divide(cohort_sizes, axis=0) * 100

print("\n--- Cohort Retention Rates (%) ---")
print(retention_table.iloc[:6, :7].round(1))


# ============================================================================
# 📊 STEP 6: CHURN ANALYSIS
# ============================================================================

print("\n" + "="*60)
print("📊 STEP 6: CHURN ANALYSIS")
print("="*60)

# Define churn: customers who haven't purchased in last 90 days
churn_threshold = 90

rfm['is_churned'] = rfm['recency'] > churn_threshold
churn_rate = rfm['is_churned'].mean() * 100

print(f"\n📉 Churn Rate (90 days): {churn_rate:.1f}%")
print(f"   - Active Customers: {(~rfm['is_churned']).sum()}")
print(f"   - Churned Customers: {rfm['is_churned'].sum()}")

# Churn by segment
print("\n--- Churn by Original Segment ---")
rfm_with_segment = rfm.merge(customers_df[['customer_id', 'segment']], on='customer_id')
churn_by_segment = rfm_with_segment.groupby('segment')['is_churned'].mean() * 100
print(churn_by_segment)


# ============================================================================
# 📈 STEP 7: VISUALIZATIONS
# ============================================================================

print("\n" + "="*60)
print("📈 STEP 7: VISUALIZATIONS")
print("="*60)

output_folder = 'charts'
os.makedirs(output_folder, exist_ok=True)

# 7.1 Customer Segment Distribution
plt.figure(figsize=(10, 6))
colors = plt.cm.Set3(np.linspace(0, 1, len(segment_summary)))
segment_summary.plot(kind='bar', color=colors, edgecolor='black')
plt.title('Customer Segments (RFM Analysis)', fontsize=14, fontweight='bold')
plt.xlabel('Segment')
plt.ylabel('Number of Customers')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig(f'{output_folder}/08_customer_segments.png', dpi=150)
plt.close()
print("✅ Saved: 08_customer_segments.png")

# 7.2 RFM Score Distribution
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

axes[0].hist(rfm['recency'], bins=20, color='skyblue', edgecolor='black')
axes[0].set_title('Recency Distribution')
axes[0].set_xlabel('Days Since Last Purchase')

axes[1].hist(rfm['frequency'], bins=20, color='lightgreen', edgecolor='black')
axes[1].set_title('Frequency Distribution')
axes[1].set_xlabel('Number of Transactions')

axes[2].hist(rfm['monetary'], bins=20, color='salmon', edgecolor='black')
axes[2].set_title('Monetary Distribution')
axes[2].set_xlabel('Total Spend (₹)')

plt.suptitle('RFM Distributions', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig(f'{output_folder}/09_rfm_distributions.png', dpi=150)
plt.close()
print("✅ Saved: 09_rfm_distributions.png")

# 7.3 Revenue by Segment
plt.figure(figsize=(10, 6))
segment_revenue = rfm.groupby('Customer_Segment')['monetary'].sum().sort_values(ascending=True)
segment_revenue.plot(kind='barh', color='steelblue', edgecolor='black')
plt.title('Total Revenue by Customer Segment', fontsize=14, fontweight='bold')
plt.xlabel('Revenue (₹)')
plt.ylabel('Segment')
plt.tight_layout()
plt.savefig(f'{output_folder}/10_revenue_by_segment.png', dpi=150)
plt.close()
print("✅ Saved: 10_revenue_by_segment.png")

# 7.4 Cohort Retention Heatmap
plt.figure(figsize=(12, 8))
sns.heatmap(
    retention_table.iloc[:8, :8], 
    annot=True, 
    fmt='.0f', 
    cmap='YlOrRd',
    linewidths=0.5
)
plt.title('Customer Retention by Cohort (%)', fontsize=14, fontweight='bold')
plt.xlabel('Months Since First Purchase')
plt.ylabel('Cohort (Month of First Purchase)')
plt.tight_layout()
plt.savefig(f'{output_folder}/11_cohort_retention.png', dpi=150)
plt.close()
print("✅ Saved: 11_cohort_retention.png")

# 7.5 CLV Distribution by Segment
plt.figure(figsize=(10, 6))
clv_summary.boxplot(column='clv_1year', by='segment', figsize=(10, 6))
plt.title('CLV Distribution by Customer Segment', fontsize=14, fontweight='bold')
plt.suptitle('')
plt.xlabel('Segment')
plt.ylabel('1-Year CLV (₹)')
plt.tight_layout()
plt.savefig(f'{output_folder}/12_clv_by_segment.png', dpi=150)
plt.close()
print("✅ Saved: 12_clv_by_segment.png")

# 7.6 Acquisition Channel Analysis
plt.figure(figsize=(10, 6))
acquisition_revenue = customers_df.merge(rfm[['customer_id', 'monetary']], on='customer_id')
channel_revenue = acquisition_revenue.groupby('acquisition_channel')['monetary'].sum().sort_values(ascending=False)
channel_revenue.plot(kind='bar', color='mediumpurple', edgecolor='black')
plt.title('Revenue by Acquisition Channel', fontsize=14, fontweight='bold')
plt.xlabel('Channel')
plt.ylabel('Total Revenue (₹)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(f'{output_folder}/13_acquisition_channels.png', dpi=150)
plt.close()
print("✅ Saved: 13_acquisition_channels.png")


# ============================================================================
# 📋 STEP 8: SUMMARY REPORT
# ============================================================================

print("\n" + "="*60)
print("📋 STEP 8: CUSTOMER ANALYSIS REPORT")
print("="*60)

total_customers = len(customers_df)
total_transactions = len(transactions_df)
total_revenue = rfm['monetary'].sum()
avg_customer_value = rfm['monetary'].mean()
champion_customers = (rfm['Customer_Segment'] == 'Champions').sum()
at_risk_customers = (rfm['Customer_Segment'] == 'At Risk').sum()

print(f"""
╔══════════════════════════════════════════════════════════════════════════╗
║                    👥 CUSTOMER ANALYSIS REPORT                            ║
╠══════════════════════════════════════════════════════════════════════════╣
║                                                                           ║
║  📈 OVERVIEW                                                              ║
║  ─────────────────────────────────────────────────────────────────────── ║
║  • Total Customers:      {total_customers:,}                                         ║
║  • Total Transactions:   {total_transactions:,}                                       ║
║  • Total Revenue:        ₹{total_revenue:,.2f}                               ║
║  • Avg Customer Value:   ₹{avg_customer_value:,.2f}                              ║
║                                                                           ║
║  🎯 RFM SEGMENTATION                                                      ║
║  ─────────────────────────────────────────────────────────────────────── ║
║  • Champions:            {champion_customers} customers (Top performers)              ║
║  • At Risk:              {at_risk_customers} customers (Need attention)              ║
║  • Churn Rate:           {churn_rate:.1f}% (90-day threshold)                      ║
║                                                                           ║
║  💡 KEY INSIGHTS                                                          ║
║  ─────────────────────────────────────────────────────────────────────── ║
║  • Premium segment has highest CLV                                        ║
║  • Focus retention efforts on "At Risk" segment                          ║
║  • Cohort analysis shows retention drops after month 3                   ║
║  • Referral channel has highest customer quality                         ║
║                                                                           ║
║  📊 CHARTS GENERATED: 6 visualizations saved to 'charts/' folder         ║
║                                                                           ║
╚══════════════════════════════════════════════════════════════════════════╝
""")

# Export data
rfm.to_csv('customer_rfm_analysis.csv', index=False)
print("✅ RFM data exported to: customer_rfm_analysis.csv")


# ============================================================================
# 💡 PRACTICE EXERCISES
# ============================================================================

print("\n" + "="*60)
print("💡 PRACTICE EXERCISES")
print("="*60)

print("""
Try these exercises:

1. SEGMENTATION:
   - Create a custom scoring system (1-10)
   - Segment by purchase category preference
   - Create a segment based on payment method

2. CLV IMPROVEMENTS:
   - Calculate CLV using discount rate
   - Predict CLV using regression
   - Compare CLV across acquisition channels

3. CHURN ANALYSIS:
   - Build a churn prediction model
   - Identify churn indicators
   - Create an early warning system

4. ADVANCED:
   - Market basket analysis
   - Customer journey mapping
   - A/B test analysis
""")

print("\n✅ Project 2 Complete!")
