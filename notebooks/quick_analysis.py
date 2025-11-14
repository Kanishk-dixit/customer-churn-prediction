"""Quick analysis script - can be converted to Jupyter notebook"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv('data/customer_churn.csv')

print("="*60)
print("CUSTOMER CHURN ANALYSIS")
print("="*60)

# Basic info
print("\n1. DATASET OVERVIEW")
print(f"Shape: {df.shape}")
print(f"\nColumns: {list(df.columns)}")
print(f"\nChurn Rate: {df['churn'].mean()*100:.1f}%")

# Missing values
print("\n2. MISSING VALUES")
print(df.isnull().sum()[df.isnull().sum() > 0])

# Churn by contract type
print("\n3. CHURN BY CONTRACT TYPE")
churn_by_contract = df.groupby('contract_type')['churn'].agg(['mean', 'count'])
print(churn_by_contract)

# Churn by tenure
print("\n4. CHURN BY TENURE")
df['tenure_group'] = pd.cut(df['tenure_months'], bins=[0, 12, 24, 48, 100], 
                            labels=['0-1yr', '1-2yr', '2-4yr', '4+yr'])
churn_by_tenure = df.groupby('tenure_group')['churn'].mean()
print(churn_by_tenure)

# Statistics
print("\n5. KEY STATISTICS")
print("\nChurned vs Non-Churned Customers:")
print(df.groupby('churn')[['monthly_charges', 'tenure_months', 'total_charges']].mean())

print("\n✅ Analysis complete! Run 'python run_pipeline.py' to train the model.")
