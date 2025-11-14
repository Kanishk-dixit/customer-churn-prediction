# 📊 Customer Churn Prediction & Analysis

A complete end-to-end data science project that predicts customer churn using machine learning. Built with Python, scikit-learn, and pandas.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3+-orange.svg)
![Status](https://img.shields.io/badge/Status-Complete-success.svg)

## 🎯 Project Goal

Predict which customers are likely to leave (churn) and identify key factors driving churn to help businesses retain customers.

## 📁 Project Structure

```
├── data/                          # Data files
├── notebooks/
│   └── analysis.ipynb            # Main analysis notebook
├── src/
│   ├── data_preprocessing.py     # Data cleaning functions
│   ├── feature_engineering.py    # Feature creation
│   └── model_training.py         # ML model training
├── results/                       # Outputs (plots, reports)
├── requirements.txt              # Dependencies
└── README.md                     # This file
```

## 🛠️ Skills Demonstrated

- **Data Cleaning**: Handling missing values, outliers
- **EDA**: Statistical analysis, visualization
- **Feature Engineering**: Creating predictive features
- **Machine Learning**: Classification models (Random Forest, XGBoost)
- **Model Evaluation**: Accuracy, precision, recall, ROC-AUC
- **Business Insights**: Actionable recommendations

## 🚀 Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Generate sample data:
```bash
python generate_data.py
```

3. Run analysis:
```bash
jupyter notebook notebooks/analysis.ipynb
```

Or run the full pipeline:
```bash
python run_pipeline.py
```

## 📈 Results

**Model Performance:**
- ✅ Accuracy: 63.5%
- ✅ ROC-AUC Score: 0.70
- ✅ Precision: 59.4%
- ✅ Recall: 55.4%

**Key Insights:**
- 📊 Monthly charges is the strongest predictor of churn
- 📉 Customers with month-to-month contracts have 60% churn rate vs 28% for yearly contracts
- ⏱️ Short tenure (< 1 year) customers show 59% churn rate
- 💰 Higher monthly charges correlate with increased churn probability

## 💼 Business Impact

This model can help businesses:
- Identify at-risk customers before they churn
- Target retention campaigns to high-risk segments
- Reduce customer acquisition costs by improving retention
- Increase customer lifetime value

## 🎓 Author

**[kanishk dixit]**
- 📧 Email: kanishk.dixit007@gmail.com
- 💼 LinkedIn: [linkedin.com/in/yourprofile](https://www.linkedin.com/in/kanishk-dixit-9a8bab385)
- 🐙 GitHub: [@yourusername](https://github.com/kanishk-dixit)

---

⭐ If you found this project helpful, please give it a star!
