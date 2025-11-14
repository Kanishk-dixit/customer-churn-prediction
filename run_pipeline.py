"""Run the complete data science pipeline"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from src.data_preprocessing import preprocess_pipeline, encode_categorical
from src.feature_engineering import create_features, select_features
from src.model_training import train_model, evaluate_model, get_feature_importance
import os

def main():
    print("="*60)
    print("CUSTOMER CHURN PREDICTION PIPELINE")
    print("="*60)
    
    # 1. Load and preprocess data
    print("\n[STEP 1] Data Preprocessing")
    df = preprocess_pipeline('data/customer_churn.csv')
    
    # 2. Feature engineering
    print("\n[STEP 2] Feature Engineering")
    df = create_features(df)
    
    # 3. Encode categorical variables
    print("\n[STEP 3] Encoding Categorical Variables")
    df = encode_categorical(df)
    
    # 4. Select features
    print("\n[STEP 4] Feature Selection")
    X, y = select_features(df)
    
    print(f"Features: {X.shape[1]}")
    print(f"Target distribution:\n{y.value_counts()}")
    
    # 5. Train model
    print("\n[STEP 5] Model Training")
    model, X_train, X_test, y_train, y_test, y_pred, y_pred_proba = train_model(X, y)
    
    # 6. Evaluate model
    print("\n[STEP 6] Model Evaluation")
    metrics = evaluate_model(y_test, y_pred, y_pred_proba)
    
    # 7. Feature importance
    print("\n[STEP 7] Feature Importance Analysis")
    importance_df = get_feature_importance(model, X.columns)
    
    # 8. Save results
    print("\n[STEP 8] Saving Results")
    os.makedirs('results', exist_ok=True)
    
    # Save feature importance
    importance_df.to_csv('results/feature_importance.csv', index=False)
    
    # Save metrics
    pd.DataFrame([metrics]).to_csv('results/model_metrics.csv', index=False)
    
    print("\n✅ Pipeline completed successfully!")
    print("📁 Results saved in 'results/' folder")
    print("\n🎯 Key Insights:")
    print(f"   • Model Accuracy: {metrics['accuracy']:.2%}")
    print(f"   • ROC-AUC Score: {metrics['roc_auc']:.3f}")
    print(f"   • Top predictor: {importance_df.iloc[0]['feature']}")

if __name__ == "__main__":
    main()
