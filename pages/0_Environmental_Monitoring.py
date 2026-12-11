import streamlit as st
import random

st.title("🌍 Environmental Monitoring")
st.info("Demo Simulation - Not real sensor data.")

temperature = random.randint(25, 40)
humidity = random.randint(40, 90)
gas = random.randint(20, 100)

st.subheader("Environmental Parameters")

col1, col2, col3 = st.columns(3)

col1.metric("Temperature", f"{temperature} °C")
col2.metric("Humidity", f"{humidity} %")
col3.metric("Gas Level", f"{gas} ppm")

st.subheader("Environment Status")

if temperature > 35 or gas > 75:
    st.warning("⚠️ Environmental Warning")
else:
    st.success("✅ Environment Normal")
