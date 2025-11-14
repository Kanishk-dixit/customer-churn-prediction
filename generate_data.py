"""Generate realistic customer churn dataset"""
import pandas as pd
import numpy as np
import os

np.random.seed(42)

def generate_churn_data(n_customers=2000):
    """Generate synthetic customer data with realistic churn patterns"""
    
    # Basic customer info
    data = {
        'customer_id': [f'C{i:05d}' for i in range(1, n_customers + 1)],
        'age': np.random.randint(18, 75, n_customers),
        'gender': np.random.choice(['Male', 'Female'], n_customers),
        'tenure_months': np.random.randint(1, 72, n_customers),
        'contract_type': np.random.choice(['Month-to-Month', 'One Year', 'Two Year'], 
                                         n_customers, p=[0.5, 0.3, 0.2]),
        'monthly_charges': np.random.uniform(20, 120, n_customers).round(2),
        'total_charges': None,  # Will calculate
        'payment_method': np.random.choice(['Credit Card', 'Bank Transfer', 'Electronic Check', 'Mailed Check'], 
                                          n_customers),
        'internet_service': np.random.choice(['DSL', 'Fiber Optic', 'No'], n_customers, p=[0.4, 0.4, 0.2]),
        'online_security': np.random.choice(['Yes', 'No', 'No Internet'], n_customers),
        'tech_support': np.random.choice(['Yes', 'No', 'No Internet'], n_customers),
        'streaming_tv': np.random.choice(['Yes', 'No', 'No Internet'], n_customers),
        'paperless_billing': np.random.choice(['Yes', 'No'], n_customers),
        'num_support_calls': np.random.poisson(2, n_customers),
    }
    
    df = pd.DataFrame(data)
    
    # Calculate total charges
    df['total_charges'] = (df['monthly_charges'] * df['tenure_months']).round(2)
    
    # Generate churn with realistic patterns
    churn_prob = 0.1  # Base probability
    
    # Increase churn probability based on factors
    churn_score = np.zeros(n_customers)
    
    # Short tenure = higher churn
    churn_score += (df['tenure_months'] < 6) * 0.4
    
    # Month-to-month contract = higher churn
    churn_score += (df['contract_type'] == 'Month-to-Month') * 0.3
    
    # High monthly charges = higher churn
    churn_score += (df['monthly_charges'] > 80) * 0.2
    
    # Many support calls = higher churn
    churn_score += (df['num_support_calls'] > 4) * 0.25
    
    # No online security = higher churn
    churn_score += (df['online_security'] == 'No') * 0.15
    
    # Electronic check payment = higher churn
    churn_score += (df['payment_method'] == 'Electronic Check') * 0.1
    
    # Generate churn based on score
    churn_prob_final = np.clip(churn_prob + churn_score, 0, 0.9)
    df['churn'] = (np.random.random(n_customers) < churn_prob_final).astype(int)
    
    # Add some missing values (realistic scenario)
    missing_indices = np.random.choice(n_customers, 50, replace=False)
    df.loc[missing_indices, 'total_charges'] = np.nan
    
    return df

if __name__ == "__main__":
    # Create directories
    os.makedirs('data', exist_ok=True)
    os.makedirs('results', exist_ok=True)
    
    # Generate data
    print("Generating customer churn dataset...")
    df = generate_churn_data(2000)
    
    # Save to CSV
    df.to_csv('data/customer_churn.csv', index=False)
    
    print(f"✅ Dataset created: data/customer_churn.csv")
    print(f"   • Total customers: {len(df)}")
    print(f"   • Churned customers: {df['churn'].sum()} ({df['churn'].mean()*100:.1f}%)")
    print(f"   • Features: {len(df.columns)}")
    print(f"\n📊 Sample data:")
    print(df.head())
    print(f"\n🎯 Next step: Run 'python run_pipeline.py' or open the Jupyter notebook")
