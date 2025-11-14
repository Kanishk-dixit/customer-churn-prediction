"""Create visualizations for the project"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# Create results directory
os.makedirs('results', exist_ok=True)

# Load data
df = pd.read_csv('data/customer_churn.csv')

print("Creating visualizations...")

# 1. Churn Rate by Contract Type
plt.figure(figsize=(10, 6))
churn_by_contract = df.groupby('contract_type')['churn'].mean() * 100
churn_by_contract.plot(kind='bar', color=['#FF6B6B', '#4ECDC4', '#45B7D1'])
plt.title('Churn Rate by Contract Type', fontsize=16, fontweight='bold')
plt.xlabel('Contract Type', fontsize=12)
plt.ylabel('Churn Rate (%)', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('results/churn_by_contract.png', dpi=300, bbox_inches='tight')
print("✅ Saved: churn_by_contract.png")

# 2. Feature Importance
plt.figure(figsize=(10, 6))
importance_df = pd.read_csv('results/feature_importance.csv')
top_10 = importance_df.head(10)
plt.barh(top_10['feature'], top_10['importance'], color='#6C5CE7')
plt.xlabel('Importance', fontsize=12)
plt.ylabel('Feature', fontsize=12)
plt.title('Top 10 Most Important Features', fontsize=16, fontweight='bold')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('results/feature_importance.png', dpi=300, bbox_inches='tight')
print("✅ Saved: feature_importance.png")

# 3. Churn Distribution
plt.figure(figsize=(8, 6))
churn_counts = df['churn'].value_counts()
colors = ['#2ECC71', '#E74C3C']
plt.pie(churn_counts, labels=['Retained', 'Churned'], autopct='%1.1f%%',
        colors=colors, startangle=90, textprops={'fontsize': 12})
plt.title('Customer Churn Distribution', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('results/churn_distribution.png', dpi=300, bbox_inches='tight')
print("✅ Saved: churn_distribution.png")

print("\n🎨 All visualizations created in 'results/' folder!")
print("📸 Use these images in your LinkedIn post and README!")
