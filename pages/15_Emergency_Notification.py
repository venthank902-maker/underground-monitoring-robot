import streamlit as st

st.set_page_config(
    page_title="Emergency Notification",
    page_icon="🚨",
    layout="wide"
)

st.title("🚨 Emergency Notification System")
st.subheader("Underground Safety Alerts")

st.info("Demo Simulation - Not connected to real sensors.")

gas_level = st.slider("Simulated Gas Level (%)", 0, 100, 30)
temperature = st.slider("Simulated Temperature (°C)", 0, 60, 30)

if gas_level >= 70 or temperature >= 40:
    st.error("🚨 EMERGENCY ALERT!")
    st.warning("Unsafe environmental conditions detected.")
else:
    st.success("🟢 Environment Status: Normal")

st.subheader("Notification Settings")

notifications = st.checkbox("Enable Dashboard Notifications", value=True)

if notifications:
    st.info("Dashboard notifications are enabled.")
else:
    st.warning("Dashboard notifications are disabled.")
