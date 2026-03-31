# 🚀 AI-Powered Customer Retention Intelligence System

Predict customer churn and understand key drivers behind customer behavior using machine learning.

---

## 🌐 Live Demo

👉 https://churn-retention-system.streamlit.app

---

## 📊 Problem Statement

Customer churn is a major challenge for subscription-based businesses. Identifying customers who are likely to leave helps companies take proactive retention measures.

---

## 🧠 Approach

- Data cleaning and preprocessing
- Exploratory Data Analysis (EDA)
- Feature engineering
- Handling imbalanced dataset
- Model training and evaluation
- Model explainability using SHAP

---

## 📓 Notebook (Full Analysis)

The complete data analysis, feature engineering, and model training process is available here:

👉 [Click here to explore the full notebook](./notebooks/cleaned_churn_analysis.ipynb)

---

## ⚙️ Model Performance

- Logistic Regression used as baseline model
- Random Forest and XGBoost explored
- Improved recall for churn prediction using class balancing
- ROC-AUC used as evaluation metric

---

## 💡 Key Insights

- Customers with month-to-month contracts are more likely to churn
- Low tenure customers have higher churn risk
- Higher monthly charges correlate with increased churn
- Lack of services like tech support and online security increases churn

---

## 🌐 Dashboard Features

- Predict churn probability
- Risk classification (Low / Medium / High)
- Business insights generation
- What-if analysis for decision support

---

## 📸 Screenshots

### 🔹 Dashboard
![Dashboard](screenshots/dashboard.png)

### 🔹 High Risk Prediction
![High Risk](screenshots/high_risk_prediction.png)

### 🔹 Medium Risk Prediction
![Medium Risk](screenshots/medium_risk_prediction.png)

### 🔹 Low Risk Prediction
![Low Risk](screenshots/low_risk_prediction.png)

---

## 🛠️ Tech Stack

- Python
- Pandas, NumPy
- Scikit-learn
- Streamlit
- SHAP

---

## 🚀 How to Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py