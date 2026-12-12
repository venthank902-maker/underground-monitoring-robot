
import streamlit as st
import pandas as pd
from sensors import get_sensor_data

st.set_page_config(page_title="Safety Alert Center", page_icon="🚨", layout="wide")

temperature, humidity, gas_level = get_sensor_data()

st.markdown("""
<style>
.stApp { background-color: #f3f6fc; }
.hero {
    background: linear-gradient(120deg, #351329, #8d2947, #d35454);
    padding: 30px;
    border-radius: 16px;
}
.hero h1 { color: white; font-size: 34px; }
.hero p { color: #ffe4e9; }
.alert-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #e1e6ef;
    min-height: 135px;
}
.alert-card h3 { color: #344b68; }
.alert-card p { color: #64748b; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
<h1>🚨 Environmental Safety Alert Center</h1>
<p>Underground Robot - Central Warning & Monitoring System</p>
<p>Temperature | Humidity | Gas Detection</p>
</div>
""", unsafe_allow_html=True)

st.info("🧪 DEMO MODE - Alerts are based on simulated sensor readings.")

# Threshold checking
temp_alert = temperature > 40
humidity_alert = humidity > 80
gas_alert = gas_level > 70

alert_count = sum([temp_alert, humidity_alert, gas_alert])

st.subheader("📊 Safety Overview")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("🌡️ Temperature", f"{temperature} °C",
              delta="HIGH" if temp_alert else "Normal",
              delta_color="inverse")

with c2:
    st.metric("💧 Humidity", f"{humidity} %",
              delta="HIGH" if humidity_alert else "Normal",
              delta_color="inverse")

with c3:
    st.metric("🌫️ Gas Level", gas_level,
              delta="DANGER" if gas_alert else "Normal",
              delta_color="inverse")

st.divider()

st.subheader("🚨 Alert Notifications")

if alert_count == 0:
    st.success("✅ ALL SYSTEMS NORMAL - No environmental alerts detected.")

if temp_alert:
    st.error(f"🌡️ HIGH TEMPERATURE ALERT! Current reading: {temperature} °C")

if humidity_alert:
    st.warning(f"💧 HIGH HUMIDITY ALERT! Current reading: {humidity}%")

if gas_alert:
    st.error(f"🌫️ GAS DANGER ALERT! Current reading: {gas_level}")

st.subheader("📋 Sensor Safety Status")

status_data = pd.DataFrame({
    "Sensor": ["Temperature", "Humidity", "Gas"],
    "Current Reading": [
        f"{temperature} °C",
        f"{humidity} %",
        str(gas_level)
    ],
    "Threshold": ["40 °C", "80 %", "70"],
    "Status": [
        "DANGER" if temp_alert else "NORMAL",
        "WARNING" if humidity_alert else "NORMAL",
        "DANGER" if gas_alert else "NORMAL"
    ]
})

st.dataframe(status_data, use_container_width=True, hide_index=True)

st.subheader("📈 Environmental Safety Levels")

a, b, c = st.columns(3)

with a:
    st.write("🌡️ Temperature")
    st.progress(min(max(float(temperature) / 60, 0.0), 1.0))

with b:
    st.write("💧 Humidity")
    st.progress(min(max(float(humidity) / 100, 0.0), 1.0))

with c:
    st.write("🌫️ Gas Level")
    st.progress(min(max(float(gas_level) / 100, 0.0), 1.0))

st.subheader("🛡️ Safety Information")

st.markdown("""
<div class="alert-card">
<h3>🚨 Automatic Alert Monitoring</h3>
<p>Temperature above 40°C, humidity above 80%,
or gas level above 70 triggers a warning.</p>
<p>The thresholds are software demo settings,
not certified underground safety limits.</p>
</div>
""", unsafe_allow_html=True)

st.divider()

st.markdown("""
<center>
<h4>🤖 UNDERGROUND MONITORING ROBOT</h4>
Environmental Safety & Alert Management System
</center>
""", unsafe_allow_html=True)
