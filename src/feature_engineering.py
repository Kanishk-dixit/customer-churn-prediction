"""Feature engineering functions"""
import pandas as pd
import numpy as np

def create_features(df):
    """Create new features from existing ones"""
    df = df.copy()
    
    # Average monthly spending
    df['avg_monthly_spend'] = df['total_charges'] / (df['tenure_months'] + 1)
    
    # Tenure categories
    df['tenure_category'] = pd.cut(df['tenure_months'], 
                                   bins=[0, 12, 24, 48, 100],
                                   labels=['0-1yr', '1-2yr', '2-4yr', '4+yr'])
    
    # High value customer flag
    df['high_value'] = (df['monthly_charges'] > df['monthly_charges'].median()).astype(int)
    
    # Service usage score (number of services)
    service_cols = ['online_security', 'tech_support', 'streaming_tv']
    df['num_services'] = sum([(df[col] == 'Yes').astype(int) for col in service_cols if col in df.columns])
    
    # Risk score based on support calls
    df['high_support_calls'] = (df['num_support_calls'] > 3).astype(int)
    
    return df

def select_features(df, target='churn'):
    """Select relevant features for modeling"""
    # Drop non-predictive columns
    drop_cols = ['customer_id', 'tenure_category']
    
    feature_cols = [col for col in df.columns if col not in drop_cols + [target]]
    
    X = df[feature_cols]
    y = df[target]
    
    return X, y
