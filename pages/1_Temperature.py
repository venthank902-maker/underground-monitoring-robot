
import streamlit as st
import pandas as pd
import random
from sensors import get_sensor_data

# Page styling
st.markdown("""
<style>
.stApp {
    background-color: #f3f6fc;
}
.hero {
    background: linear-gradient(120deg, #09203f, #174f80, #078b91);
    padding: 30px;
    border-radius: 16px;
    margin-bottom: 20px;
}
.hero h1 {
    color: white;
    font-size: 34px;
}
.hero p {
    color: #dcecff;
    font-size: 16px;
}
.card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #dce5f0;
    min-height: 125px;
}
.card h3 {
    color: #164b79;
}
.card p {
    color: #53657c;
}
</style>
""", unsafe_allow_html=True)

# Get sensor data
temperature, humidity, gas_level = get_sensor_data()

# Header
st.markdown("""
<div class="hero">
    <h1>🌡️ Temperature Monitoring</h1>
    <p>Underground Environmental Safety Monitoring System</p>
    <p>Real-time interface | Python | Streamlit</p>
</div>
""", unsafe_allow_html=True)

st.info("🧪 DEMO MODE - Simulated sensor readings, not real hardware data.")

# Status
if temperature > 40:
    status = "HIGH TEMPERATURE"
else:
    status = "NORMAL"

# Main metrics
st.subheader("📊 Temperature Overview")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("🌡️ Current Temperature",
              f"{temperature} °C")

with c2:
    st.metric("🎯 Safety Threshold", "40 °C")

with c3:
    st.metric("⚙️ System Status", status)

# Alert
st.subheader("🚨 Temperature Safety Alert")

if temperature > 40:
    st.error("⚠️ HIGH TEMPERATURE ALERT! Check environmental conditions.")
else:
    st.success("✅ Temperature is within the configured safety limit.")

# Temperature level
st.subheader("🌡️ Temperature Level")

level = max(0.0, min(float(temperature) / 60.0, 1.0))
st.progress(level)
st.caption("Temperature scale: 0°C to 60°C")

# History
st.subheader("📈 Temperature History Graph")

if "temperature_history" not in st.session_state:
    st.session_state.temperature_history = [
        max(0, temperature + random.randint(-5, 5))
        for _ in range(7)
    ]

st.session_state.temperature_history.append(temperature)
st.session_state.temperature_history = (
    st.session_state.temperature_history[-20:]
)

chart_data = pd.DataFrame({
    "Temperature (°C)": st.session_state.temperature_history
})

st.line_chart(chart_data, height=350)

st.caption("Demo temperature trend. Historical points are simulated.")

# Information cards
st.subheader("🔍 Temperature Information")

c4, c5 = st.columns(2)

with c4:
    st.markdown("""
    <div class="card">
        <h3>🌡️ Temperature Sensor</h3>
        <p>Monitors underground temperature conditions
        and provides readings for environmental analysis.</p>
    </div>
    """, unsafe_allow_html=True)

with c5:
    st.markdown("""
    <div class="card">
        <h3>🚨 Safety Monitoring</h3>
        <p>Checks temperature against the configured
        threshold and displays warning messages.</p>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.divider()

st.markdown("""
<div style="text-align:center; color:#718096;">
    <h4>🤖 UNDERGROUND MONITORING ROBOT</h4>
    <p>Temperature Monitoring Module</p>
    <p>Python | Streamlit | Environmental Safety</p>
</div>
""", unsafe_allow_html=True)
