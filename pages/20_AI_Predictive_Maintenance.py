import streamlit as st

st.set_page_config(
    page_title="AI Predictive Maintenance",
    page_icon="🔧",
    layout="wide"
)

st.title("🔧 AI Predictive Maintenance")
st.subheader("Underground Robot Maintenance Analysis")

st.info("Demo Simulation - Not real sensor data")

battery = st.slider("Battery Level (%)", 0, 100, 80)
motor = st.slider("Motor Temperature (°C)", 20, 100, 45)
vibration = st.slider("Motor Vibration Level (%)", 0, 100, 20)

st.subheader("Maintenance Analysis")

risk = 0

if battery < 30:
    risk += 35

if motor > 70:
    risk += 35

if vibration > 60:
    risk += 30

st.metric("Maintenance Risk Score", f"{risk}%")
st.progress(risk)

if risk >= 70:
    st.error("High Risk - Maintenance Required")
elif risk >= 35:
    st.warning("Medium Risk - Inspection Recommended")
else:
    st.success("Low Risk - Robot Condition Normal")

st.subheader("Recommended Actions")

if battery < 30:
    st.write("- Check battery and charging system.")

if motor > 70:
    st.write("- Inspect motor temperature.")

if vibration > 60:
    st.write("- Inspect motor mounting and vibration.")

if risk == 0:
    st.write("- Continue routine monitoring.")

st.caption("Illustrative project simulation, not a real fault prediction.")
