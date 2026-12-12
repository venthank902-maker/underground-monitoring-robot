
import streamlit as st
from datetime import datetime
from zoneinfo import ZoneInfo

from ai_model import predict_risk

st.set_page_config(
    page_title="AI Risk Prediction",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI-Based Underground Risk Prediction")

st.caption(
    "Machine Learning Based Software Simulation"
)

now = datetime.now(ZoneInfo("Asia/Kolkata"))

st.info(
    "Simulation Mode | " +
    now.strftime("%d-%m-%Y | %I:%M:%S %p IST")
)

st.subheader("Environmental Parameters")

col1, col2 = st.columns(2)

with col1:
    temperature = st.slider(
        "Temperature (°C)", 0, 80, 30
    )

    humidity = st.slider(
        "Humidity (%)", 0, 100, 50
    )

with col2:
    gas = st.slider(
        "Gas Level", 0, 100, 20
    )

    obstacle = st.slider(
        "Obstacle Distance (cm)", 0, 150, 100
    )

if st.button("Predict Underground Risk", type="primary"):

    risk, confidence = predict_risk(
        temperature,
        humidity,
        gas,
        obstacle
    )

    st.subheader("AI Prediction Result")

    if risk == "High":
        st.error("HIGH RISK DETECTED")

    elif risk == "Medium":
        st.warning("MEDIUM RISK DETECTED")

    else:
        st.success("LOW RISK DETECTED")

    st.metric("Model Confidence", f"{confidence}%")

    st.write("**Predicted Risk Level:**", risk)

    st.caption(
        "This is an experimental prediction using "
        "demo training data, not a real safety assessment."
    )

