# 🤖 AI-Powered Customer Retention Intelligence System

An end-to-end machine learning application to predict customer churn and provide actionable business insights.

---

## 🚀 Features

- Predict customer churn probability
- Risk classification (Low / Medium / High)
- Business insights for retention strategies
- Key risk driver identification
- What-if analysis for decision making
- Interactive Streamlit dashboard

---

## 📸 Screenshots

### Dashboard Interface
![Dashboard](screenshots/dashboard.png)

### High Risk Prediction
![High Risk](screenshots/high_risk_prediction.png)

### Medium Risk Prediction
![Medium Risk](screenshots/medium_risk_prediction.png)

### Low Risk Prediction
![Low Risk](screenshots/low_risk_prediction.png)

---

## 📊 Problem Statement

Customer churn leads to revenue loss. This project aims to identify at-risk customers and provide insights to improve retention.

---

## 🧠 Approach

- Performed EDA to identify key churn patterns
- Engineered features to improve model performance
- Trained multiple models and optimized for recall
- Built an interactive dashboard for real-time prediction

---

## 📓 Notebook (Full Analysis)

The complete data analysis, feature engineering, and model training process is available here:

👉 [Click here to explore the full notebook](./notebooks/cleaned_churn_analysis.ipynb)

---

## ⚙️ Model Performance

- ROC-AUC: ~0.83
- Recall improved from ~48% to ~80%
- Focused on minimizing false negatives

---

## 🌐 How to Run

```bash
pip install -r requirements.txt
streamlit run app.py