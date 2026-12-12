
import streamlit as st
import pandas as pd
import random
from datetime import datetime

st.set_page_config(
    page_title="Live Humidity Monitoring",
    page_icon="💧",
    layout="wide"
)

if "live_humidity" not in st.session_state:
    st.session_state.live_humidity = 60.0

if "humidity_history" not in st.session_state:
    st.session_state.humidity_history = []

if "humidity_running" not in st.session_state:
    st.session_state.humidity_running = False

st.markdown("""
<style>
.stApp {background-color:#f3f6fc;}
.hero {
    background:linear-gradient(120deg,#09203f,#176b87,#08a6a6);
    padding:28px;
    border-radius:16px;
}
.hero h1 {color:white;}
.hero p {color:#e0f5ff;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
<h1>💧 LIVE HUMIDITY MONITORING</h1>
<p>Underground Moisture & Environmental Monitoring System</p>
<p>Automatic Humidity Simulation & Safety Alerts</p>
</div>
""", unsafe_allow_html=True)

st.info("🧪 SIMULATION MODE - No physical humidity sensor connected.")

a, b = st.columns(2)

with a:
    if st.button("▶️ START LIVE MONITORING",
                 use_container_width=True):
        st.session_state.humidity_running = True

with b:
    if st.button("⏹️ STOP MONITORING",
                 use_container_width=True):
        st.session_state.humidity_running = False

@st.fragment(run_every="5s")
def live_humidity():

    if st.session_state.humidity_running:

        change = random.uniform(-2, 2)

        st.session_state.live_humidity = round(
            max(20, min(95,
                st.session_state.live_humidity + change)), 1
        )

        st.session_state.humidity_history.append({
            "Time": datetime.now().strftime("%H:%M:%S"),
            "Humidity": st.session_state.live_humidity
        })

        st.session_state.humidity_history = (
            st.session_state.humidity_history[-30:]
        )

    humidity = st.session_state.live_humidity

    st.subheader("📊 Live Humidity Overview")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("💧 Humidity", f"{humidity}%")

    with c2:
        st.metric("🎯 Safety Threshold", "80%")

    with c3:
        st.metric(
            "⚙️ Status",
            "HIGH" if humidity > 80 else "NORMAL"
        )

    if humidity > 80:
        st.error("🚨 HIGH HUMIDITY ALERT!")
    else:
        st.success("✅ Humidity within configured limit.")

    st.subheader("💧 Humidity Level")
    st.progress(min(max(humidity / 100, 0.0), 1.0))

    st.subheader("📈 Live Humidity Graph")

    if st.session_state.humidity_history:

        df = pd.DataFrame(
            st.session_state.humidity_history
        )

        st.line_chart(
            df.set_index("Time"),
            height=350
        )
    else:
        st.info("Start monitoring to view live graph.")

    st.caption(
        "Values are simulated. Updates every 5 seconds while monitoring is active."
    )

live_humidity()

st.divider()
st.caption("UNDERGROUND MONITORING ROBOT | Humidity Simulation")
