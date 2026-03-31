import streamlit as st
import pandas as pd
import joblib

# -------------------------
# PAGE CONFIG
# -------------------------
st.set_page_config(page_title="Churn Intelligence System", layout="centered")

# -------------------------
# CUSTOM CSS (CLEAN UI)
# -------------------------
st.markdown("""
<style>
body {
    background-color: #0f172a;
}
h1, h2, h3 {
    color: #e2e8f0;
}
.stButton>button {
    background-color: #22c55e;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# -------------------------
# LOAD MODEL
# -------------------------
model = joblib.load("churn_model.pkl")
model_columns = joblib.load("model_columns.pkl")

# -------------------------
# TITLE
# -------------------------
st.title("🤖 AI-Powered Customer Retention Intelligence System")
st.write("Predict churn risk and understand customer behavior")

# -------------------------
# INPUTS
# -------------------------
tenure = st.number_input("Tenure (months)", min_value=0, max_value=72, step=1)

monthly_charges = st.number_input(
    "Monthly Charges",
    min_value=0,
    max_value=200,
    step=1
)

contract = st.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])
internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
tech_support = st.selectbox("Tech Support", ["Yes", "No"])
online_security = st.selectbox("Online Security", ["Yes", "No"])

# -------------------------
# PREPARE INPUT
# -------------------------
input_df = pd.DataFrame(columns=model_columns)
input_df.loc[0] = 0

input_df["tenure"] = tenure
input_df["MonthlyCharges"] = monthly_charges

if contract == "One year":
    input_df["Contract_One year"] = 1
elif contract == "Two year":
    input_df["Contract_Two year"] = 1

if internet == "Fiber optic":
    input_df["InternetService_Fiber optic"] = 1

if tech_support == "Yes":
    input_df["TechSupport_Yes"] = 1

if online_security == "Yes":
    input_df["OnlineSecurity_Yes"] = 1

# -------------------------
# PREDICTION
# -------------------------
if st.button("Predict Churn"):

    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1]

    st.subheader("📊 Prediction Result")

    # Result
    if prediction == 1:
        st.error("⚠️ Customer is likely to churn")
    else:
        st.success("✅ Customer is likely to stay")

    # Probability
    st.write(f"📈 Churn Probability: {probability:.2f}")
    st.progress(probability)

    # Risk Level
    if probability > 0.8:
        st.error("🔴 High Risk Customer")
    elif probability > 0.5:
        st.warning("🟡 Medium Risk Customer")
    else:
        st.success("🟢 Low Risk Customer")

    # -------------------------
    # BUSINESS INSIGHT
    # -------------------------
    st.markdown("### 💡 Business Insight")

    if prediction == 1:
        st.warning(
            "Customer is at high risk. Consider offering discounts, improving service quality, or engaging with retention strategies."
        )
    else:
        st.success(
            "Customer shows strong retention signals. Maintain engagement and service quality."
        )

    # -------------------------
    # RISK DRIVERS (SMART SHAP ALTERNATIVE)
    # -------------------------
    st.markdown("### 🔍 Key Risk Drivers")

    drivers = []

    if monthly_charges > 80:
        drivers.append("High monthly charges")

    if tenure < 12:
        drivers.append("Low tenure (new customer)")

    if contract == "Month-to-month":
        drivers.append("Short-term contract")

    if internet == "Fiber optic":
        drivers.append("Fiber optic service (higher churn segment)")

    if tech_support == "No":
        drivers.append("No tech support")

    if online_security == "No":
        drivers.append("No online security")

    if len(drivers) > 0:
        for d in drivers:
            st.write(f"- {d}")
    else:
        st.write("No strong risk factors detected")

    # -------------------------
    # WHAT-IF ANALYSIS
    # -------------------------
    st.markdown("### 🔄 What-if Analysis")

    modified_df = input_df.copy()
    modified_df["MonthlyCharges"] = max(0, monthly_charges - 10)

    new_prob = model.predict_proba(modified_df)[0][1]

    st.write(
        f"If monthly charges decrease by 10, churn probability becomes: **{new_prob:.2f}**"
    )