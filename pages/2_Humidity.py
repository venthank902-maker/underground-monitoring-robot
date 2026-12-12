
import streamlit as st
import pandas as pd
from sensors import get_sensor_data

st.set_page_config(page_title="Humidity Monitoring", page_icon="💧", layout="wide")

temperature, humidity, gas_level = get_sensor_data()

st.markdown("""
<style>
.stApp { background-color: #f3f6fc; }
.hero {
    background: linear-gradient(120deg, #09203f, #176b87, #08a6a6);
    padding: 30px;
    border-radius: 16px;
}
.hero h1 { color: white; font-size: 34px; }
.hero p { color: #e0f5ff; }
.card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #dce5f0;
}
.card h3 { color: #176b87; }
.card p { color: #53657c; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
<h1>💧 Humidity Monitoring</h1>
<p>Underground Moisture & Environmental Monitoring System</p>
<p>Python | Streamlit | Sensor Analysis</p>
</div>
""", unsafe_allow_html=True)

st.info("🧪 DEMO MODE - Simulated sensor readings.")

st.subheader("📊 Humidity Overview")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("💧 Current Humidity", f"{humidity}%")

with c2:
    st.metric("🎯 Safety Threshold", "80%")

with c3:
    st.metric("⚙️ System Status",
              "HIGH" if humidity > 80 else "NORMAL")

st.subheader("🚨 Humidity Safety Status")

if humidity > 80:
    st.error("⚠️ HIGH HUMIDITY ALERT! Check moisture conditions.")
else:
    st.success("✅ Humidity is within the configured safety limit.")

st.subheader("💧 Humidity Level")
st.progress(min(max(float(humidity) / 100, 0.0), 1.0))
st.caption("Humidity scale: 0% to 100%")

st.subheader("📈 Humidity History")

if "humidity_history" not in st.session_state:
    st.session_state.humidity_history = []

st.session_state.humidity_history.append(humidity)
st.session_state.humidity_history = st.session_state.humidity_history[-20:]

chart = pd.DataFrame({
    "Humidity (%)": st.session_state.humidity_history
})

st.line_chart(chart, height=350)
st.caption("Demo history collected when this page runs.")

st.subheader("🔍 Humidity Information")

a, b = st.columns(2)

with a:
    st.markdown("""
    <div class="card">
    <h3>💧 Moisture Detection</h3>
    <p>Monitors humidity levels in the underground
    environment for safety analysis.</p>
    </div>
    """, unsafe_allow_html=True)

with b:
    st.markdown("""
    <div class="card">
    <h3>🚨 Humidity Alert</h3>
    <p>Displays a warning when humidity exceeds
    the configured 80% threshold.</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()
st.markdown("<center>🤖 UNDERGROUND MONITORING ROBOT<br>Humidity Monitoring Module</center>",
            unsafe_allow_html=True)
