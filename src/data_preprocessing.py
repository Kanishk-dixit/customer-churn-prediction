"""Data cleaning and preprocessing functions"""
import pandas as pd
import numpy as np

def load_data(filepath):
    """Load dataset from CSV"""
    return pd.read_csv(filepath)

def handle_missing_values(df):
    """Handle missing values in the dataset"""
    df = df.copy()
    
    # Fill missing values for all numeric columns
    for col in df.select_dtypes(include=[np.number]).columns:
        if df[col].isnull().sum() > 0:
            df[col].fillna(df[col].median(), inplace=True)
    
    return df

def encode_categorical(df):
    """Encode categorical variables"""
    df = df.copy()
    
    # Binary encoding for gender
    if 'gender' in df.columns:
        df['gender'] = (df['gender'] == 'Male').astype(int)
    
    if 'paperless_billing' in df.columns:
        df['paperless_billing'] = (df['paperless_billing'] == 'Yes').astype(int)
    
    # One-hot encoding for multi-category features
    categorical_cols = []
    if 'contract_type' in df.columns:
        categorical_cols.append('contract_type')
    if 'payment_method' in df.columns:
        categorical_cols.append('payment_method')
    if 'internet_service' in df.columns:
        categorical_cols.append('internet_service')
    if 'online_security' in df.columns:
        categorical_cols.append('online_security')
    if 'tech_support' in df.columns:
        categorical_cols.append('tech_support')
    if 'streaming_tv' in df.columns:
        categorical_cols.append('streaming_tv')
    
    if categorical_cols:
        df = pd.get_dummies(df, columns=categorical_cols, drop_first=True)
    
    return df

def remove_outliers(df, columns, threshold=3):
    """Remove outliers using z-score method"""
    df = df.copy()
    
    for col in columns:
        if col in df.columns and df[col].dtype in [np.float64, np.int64]:
            z_scores = np.abs((df[col] - df[col].mean()) / df[col].std())
            df = df[z_scores < threshold]
    
    return df

def preprocess_pipeline(filepath):
    """Complete preprocessing pipeline"""
    print("Loading data...")
    df = load_data(filepath)
    
    print(f"Initial shape: {df.shape}")
    
    print("Handling missing values...")
    df = handle_missing_values(df)
    
    print("Removing outliers...")
    df = remove_outliers(df, ['monthly_charges', 'total_charges'])
    
    print(f"Final shape: {df.shape}")
    
    return df
