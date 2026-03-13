import streamlit as st
import pickle
import pandas as pd

# Load model
model = pickle.load(open("fraud_model_user.pkl","rb"))

st.title("🔐 Behavioral Fraud Detection System")

st.write("Adjust the sliders to simulate user behavior and predict fraud risk.")

st.sidebar.header("User Behaviour Inputs")

# Sliders
login_hour = st.sidebar.slider("Login Hour",0,23,12)

session_duration_sec = st.sidebar.slider(
    "Session Duration (seconds)",0,5000,500)

typing_speed_cps = st.sidebar.slider(
    "Typing Speed (characters/sec)",0,20,5)

mouse_click_rate = st.sidebar.slider(
    "Mouse Click Rate",0,50,10)

device_switch_count = st.sidebar.slider(
    "Device Switch Count",0,10,1)

ip_change_count = st.sidebar.slider(
    "IP Change Count",0,10,0)

failed_login_attempts = st.sidebar.slider(
    "Failed Login Attempts",0,10,0)

location_change_km = st.sidebar.slider(
    "Location Change (km)",0,1000,10)

account_age_days = st.sidebar.slider(
    "Account Age (days)",0,2000,365)

browser_switch_count = st.sidebar.slider(
    "Browser Switch Count",0,10,1)

session_requests = st.sidebar.slider(
    "Session Requests",0,500,50)


# Prediction button
if st.button("Predict Fraud"):

    input_data = pd.DataFrame([[login_hour,
                                session_duration_sec,
                                typing_speed_cps,
                                mouse_click_rate,
                                device_switch_count,
                                ip_change_count,
                                failed_login_attempts,
                                location_change_km,
                                account_age_days,
                                browser_switch_count,
                                session_requests]],
                               columns=[
                                "login_hour",
                                "session_duration_sec",
                                "typing_speed_cps",
                                "mouse_click_rate",
                                "device_switch_count",
                                "ip_change_count",
                                "failed_login_attempts",
                                "location_change_km",
                                "account_age_days",
                                "browser_switch_count",
                                "session_requests"
                               ])

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.error(f"⚠ Fraud Detected | Risk Score: {probability:.2f}")
    else:
        st.success(f"✅ Normal Activity | Risk Score: {probability:.2f}")