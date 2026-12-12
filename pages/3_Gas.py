
import streamlit as st
import pandas as pd
from sensors import get_sensor_data

st.set_page_config(page_title="Gas Monitoring", page_icon="🌫️", layout="wide")

temperature, humidity, gas_level = get_sensor_data()

st.markdown("""
<style>
.stApp { background-color: #f3f6fc; }
.hero {
    background: linear-gradient(120deg, #10213d, #344c70, #087e78);
    padding: 30px;
    border-radius: 16px;
}
.hero h1 { color: white; font-size: 34px; }
.hero p { color: #e0edf7; }
.card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #dce5f0;
}
.card h3 { color: #245b70; }
.card p { color: #53657c; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
<h1>🌫️ Underground Gas Detection</h1>
<p>Gas Level Monitoring & Environmental Safety System</p>
<p>Python | Streamlit | Gas Analysis</p>
</div>
""", unsafe_allow_html=True)

st.info("🧪 DEMO MODE - Simulated gas readings. No physical gas sensor connected.")

st.subheader("📊 Gas Monitoring Overview")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("🌫️ Gas Level", gas_level)

with c2:
    st.metric("🎯 Safety Threshold", "70")

with c3:
    st.metric("⚙️ Gas Status",
              "DANGER" if gas_level > 70 else "NORMAL")

st.subheader("🚨 Gas Safety Alert")

if gas_level > 70:
    st.error("⚠️ DANGER! High Gas Level Detected. Check the environment.")
else:
    st.success("✅ Gas level is within the configured safety limit.")

st.subheader("📊 Gas Concentration Level")
st.progress(min(max(float(gas_level) / 100, 0.0), 1.0))
st.caption("Illustrative gas-level scale: 0 to 100 units. Not a calibrated concentration measurement.")

st.subheader("📈 Gas Level History")

if "gas_history" not in st.session_state:
    st.session_state.gas_history = []

st.session_state.gas_history.append(gas_level)
st.session_state.gas_history = st.session_state.gas_history[-20:]

chart = pd.DataFrame({
    "Gas Level": st.session_state.gas_history
})

st.line_chart(chart, height=350)
st.caption("Demo history collected when this page runs.")

st.subheader("🔍 Gas Detection Information")

a, b = st.columns(2)

with a:
    st.markdown("""
    <div class="card">
    <h3>🌫️ Gas Monitoring</h3>
    <p>Observes simulated gas-level readings
    for underground environmental analysis.</p>
    </div>
    """, unsafe_allow_html=True)

with b:
    st.markdown("""
    <div class="card">
    <h3>🚨 Danger Detection</h3>
    <p>Displays a danger alert when the gas
    reading exceeds the configured threshold of 70.</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()
st.markdown("<center>🤖 UNDERGROUND MONITORING ROBOT<br>Gas Detection Module</center>",
            unsafe_allow_html=True)

