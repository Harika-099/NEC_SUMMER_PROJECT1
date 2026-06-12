import streamlit as st
import pandas as pd
import numpy as np
import joblib

st.set_page_config(page_title="Prediction", layout="wide")

st.title("🤖 Churn Prediction")

df = pd.read_csv(
    "data/customer_churn_dataset-training-master.csv"
)

model = joblib.load("churn_model.pkl")
encoders = joblib.load("encoders.pkl")

age = st.number_input("Age", 18, 100, 30)

gender = st.selectbox(
    "Gender",
    df["Gender"].unique()
)

tenure = st.number_input(
    "Tenure",
    0,
    100,
    12
)

usage = st.number_input(
    "Usage Frequency",
    0,
    100,
    20
)

support = st.number_input(
    "Support Calls",
    0,
    50,
    2
)

payment = st.number_input(
    "Payment Delay",
    0,
    100,
    5
)

subscription = st.selectbox(
    "Subscription Type",
    df["Subscription Type"].unique()
)

contract = st.selectbox(
    "Contract Length",
    df["Contract Length"].unique()
)

spend = st.number_input(
    "Total Spend",
    0.0,
    100000.0,
    1000.0
)

interaction = st.number_input(
    "Last Interaction",
    0,
    365,
    30
)

if st.button("Predict Churn"):

    gender_encoded = encoders["Gender"].transform([gender])[0]

    subscription_encoded = encoders[
        "Subscription Type"
    ].transform([subscription])[0]

    contract_encoded = encoders[
        "Contract Length"
    ].transform([contract])[0]

    data = np.array([[
        age,
        gender_encoded,
        tenure,
        usage,
        support,
        payment,
        subscription_encoded,
        contract_encoded,
        spend,
        interaction
    ]])

    prediction = model.predict(data)[0]

    probability = (
        model.predict_proba(data)[0][1]
        * 100
    )

    st.metric(
        "Churn Probability",
        f"{probability:.2f}%"
    )

    if prediction == 1:
        st.error("⚠ Customer Likely To Churn")
    else:
        st.success("✅ Customer Likely To Stay")