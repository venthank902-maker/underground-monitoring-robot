
import streamlit as st
import pandas as pd
import random
from datetime import datetime

st.set_page_config(
    page_title="Live Temperature Monitoring",
    page_icon="🌡️",
    layout="wide"
)

# Initial values
if "live_temp" not in st.session_state:
    st.session_state.live_temp = 30.0

if "temp_history" not in st.session_state:
    st.session_state.temp_history = []

if "temp_running" not in st.session_state:
    st.session_state.temp_running = False

st.markdown("""
<style>
.stApp {background-color:#f3f6fc;}
.hero {
    background:linear-gradient(120deg,#09203f,#174c78,#078b91);
    padding:28px;
    border-radius:16px;
}
.hero h1 {color:white;}
.hero p {color:#e0edf7;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
<h1>🌡️ LIVE TEMPERATURE MONITORING</h1>
<p>Underground Environmental Monitoring System</p>
<p>Automatic Temperature Simulation & Safety Alerts</p>
</div>
""", unsafe_allow_html=True)

st.info("🧪 SIMULATION MODE - No physical temperature sensor connected.")

# Controls
c1, c2 = st.columns(2)

with c1:
    if st.button("▶️ START LIVE MONITORING",
                 use_container_width=True):
        st.session_state.temp_running = True

with c2:
    if st.button("⏹️ STOP MONITORING",
                 use_container_width=True):
        st.session_state.temp_running = False

# Live updating section
@st.fragment(run_every="5s")
def live_temperature():

    if st.session_state.temp_running:

        change = random.uniform(-1.5, 1.5)

        st.session_state.live_temp = round(
            max(15, min(55,
                st.session_state.live_temp + change)), 1
        )

        st.session_state.temp_history.append({
            "Time": datetime.now().strftime("%H:%M:%S"),
            "Temperature": st.session_state.live_temp
        })

        st.session_state.temp_history = (
            st.session_state.temp_history[-30:]
        )

    temp = st.session_state.live_temp

    st.subheader("📊 Live Temperature Overview")

    a, b, c = st.columns(3)

    with a:
        st.metric("🌡️ Temperature", f"{temp} °C")

    with b:
        st.metric("🎯 Safety Threshold", "40 °C")

    with c:
        st.metric(
            "⚙️ Status",
            "HIGH" if temp > 40 else "NORMAL"
        )

    if temp > 40:
        st.error("🚨 HIGH TEMPERATURE ALERT!")
    else:
        st.success("✅ Temperature within configured limit.")

    st.subheader("📈 Live Temperature Graph")

    if st.session_state.temp_history:
        df = pd.DataFrame(st.session_state.temp_history)
        st.line_chart(
            df.set_index("Time"),
            height=350
        )
    else:
        st.info("Start monitoring to view live graph.")

    st.caption(
        "Values are simulated. Updates every 5 seconds while monitoring is active."
    )

live_temperature()

st.divider()
st.caption("UNDERGROUND MONITORING ROBOT | Temperature Simulation")
