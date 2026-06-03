import streamlit as st
import pandas as pd
import joblib
import traceback
import os

# Load model with error handling and logging
model = None
try:
    model = joblib.load("fraud_detection_model.pkl")
except Exception as e:
    err = traceback.format_exc()
    st.error("Failed to load model. Check integration_errors.log for details.")
    # write error to integration_errors.log so notebook/test can collect it too
    try:
        with open("integration_errors.log", "w", encoding="utf-8") as f:
            f.write(err)
    except Exception:
        pass

st.title("Fraud Detection App")

st.markdown(
    "Please enter the details of the transaction to predict if it is fraudulent or not."
)

st.divider()

# Inputs
transaction_type = st.selectbox(
    "Transaction Type",
    ["PAYMENT", "TRANSFER", "CASH_OUT", "DEBIT", "DEPOSIT"]
)

amount = st.number_input(
    "Amount",
    min_value=0.0,
    value=1000.0
)

oldbalanceOrg = st.number_input(
    "Old Balance (Sender)",
    min_value=0.0,
    value=10000.0
)

newbalanceOrig = st.number_input(
    "New Balance (Sender)",
    min_value=0.0,
    value=9000.0
)

oldbalanceDest = st.number_input(
    "Old Balance (Receiver)",
    min_value=0.0,
    value=0.0
)

newbalanceDest = st.number_input(
    "New Balance (Receiver)",
    min_value=0.0,
    value=0.0
)

if st.button("Predict"):

    input_data = pd.DataFrame([{
        "type": transaction_type,
        "amount": amount,
        "oldbalanceOrg": oldbalanceOrg,
        "newbalanceOrig": newbalanceOrig,
        "oldbalanceDest": oldbalanceDest,
        "newbalanceDest": newbalanceDest
    }])

    prediction = model.predict(input_data)[0]

    st.subheader(f"Prediction: {int(prediction)}")

    if prediction == 1:
        st.error("The transaction is predicted to be fraudulent.")
    else:
        st.success("The transaction is predicted to be legitimate.")