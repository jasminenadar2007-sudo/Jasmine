import os
import joblib
import numpy as np
import streamlit as st
from tensorflow.keras.models import load_model

# Resolve paths relative to this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "churn_model.keras")
SCALER_PATH = os.path.join(BASE_DIR, "scaler.joblib")

st.set_page_config(page_title="Bank Customer Churn Predictor", page_icon="🏦")
st.title("🏦 Customer Churn Prediction (ANN)")
st.write("Enter customer details below to predict whether they will leave the bank.")

@st.cache_resource
def load_artifacts():
    model = load_model(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    return model, scaler

model, scaler = load_artifacts()

# User Inputs
col1, col2 = st.columns(2)

with col1:
    geography = st.selectbox("Geography", ["France", "Germany", "Spain"])
    gender = st.selectbox("Gender", ["Female", "Male"])
    age = st.slider("Age", min_value=18, max_value=92, value=40)
    tenure = st.slider("Tenure (Years)", min_value=0, max_value=10, value=3)
    num_of_products = st.selectbox("Number of Products", [1, 2, 3, 4])

with col2:
    credit_score = st.number_input("Credit Score", min_value=300, max_value=850, value=600)
    balance = st.number_input("Account Balance ($)", min_value=0.0, value=60000.0, step=1000.0)
    estimated_salary = st.number_input("Estimated Salary ($)", min_value=0.0, value=50000.0, step=1000.0)
    has_cr_card = st.selectbox("Has Credit Card?", ["Yes", "No"])
    is_active_member = st.selectbox("Is Active Member?", ["Yes", "No"])

if st.button("Predict Churn", type="primary"):
    gender_encoded = 1 if gender == "Male" else 0
    cr_card_encoded = 1 if has_cr_card == "Yes" else 0
    active_encoded = 1 if is_active_member == "Yes" else 0

    expected_features = getattr(scaler, "n_features_in_", 12)

    if expected_features == 12:
        # Standard ColumnTransformer with OneHotEncoder() (France, Germany, Spain)
        geo_france = 1 if geography == "France" else 0
        geo_germany = 1 if geography == "Germany" else 0
        geo_spain = 1 if geography == "Spain" else 0
        raw_features = np.array([[
            geo_france, geo_germany, geo_spain,
            credit_score, gender_encoded, age, tenure,
            balance, num_of_products, cr_card_encoded,
            active_encoded, estimated_salary
        ]])
    else:
        # OneHotEncoder(drop='first') (Germany, Spain)
        geo_germany = 1 if geography == "Germany" else 0
        geo_spain = 1 if geography == "Spain" else 0
        raw_features = np.array([[
            geo_germany, geo_spain,
            credit_score, gender_encoded, age, tenure,
            balance, num_of_products, cr_card_encoded,
            active_encoded, estimated_salary
        ]])

    scaled_features = scaler.transform(raw_features)
    prediction_prob = float(model.predict(scaled_features)[0][0])

    st.subheader("Prediction Result")
    st.metric("Churn Probability", f"{prediction_prob * 100:.2f}%")

    if prediction_prob > 0.5:
        st.error("⚠️ High risk: This customer is likely to leave the bank.")
    else:
        st.success("✅ Low risk: This customer is likely to stay.")