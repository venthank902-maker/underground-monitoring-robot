
import streamlit as st
import pandas as pd
from datetime import datetime
from zoneinfo import ZoneInfo
from sensors import get_sensor_data

st.set_page_config(
    page_title="Live Humidity Monitoring",
    page_icon="💧",
    layout="wide"
)

if "humidity_history" not in st.session_state:
    st.session_state.humidity_history = []

if "humidity_last_record" not in st.session_state:
    st.session_state.humidity_last_record = None

st.markdown("""
<style>
.stApp {
    background-color: #F4F9FF;
}
.hero-header {
    background: linear-gradient(110deg, #102D4D, #087E99);
    padding: 35px 28px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 5px 18px rgba(0,60,100,0.18);
}
.hero-header h1 {
    color: white !important;
    font-size: 36px !important;
    font-weight: 800 !important;
}
.hero-header p {
    color: #F0F9FF !important;
}
[data-testid="stMetric"] {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #B9DDF5;
    box-shadow: 0 4px 12px rgba(0,80,150,0.08);
}
[data-testid="stMetricLabel"] {
    color: #075985 !important;
    font-weight: bold;
}
[data-testid="stMetricValue"] {
    color: #0369A1 !important;
    font-weight: bold;
}
h2, h3 {
    color: #075985 !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-header">
    <h1>💧 LIVE HUMIDITY MONITORING</h1>
    <p>Underground Environmental Monitoring System</p>
    <p>Automatic Humidity Simulation & Safety Alerts</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="text-align:center;padding:20px;">
    <div class="water-animation">💧</div>
    <h3 style="color:#0284C7 !important;">
        HUMIDITY MONITORING SYSTEM
    </h3>
</div>

<style>
.water-animation {
    font-size:110px;
    display:inline-block;
    animation: waterMove 1.2s infinite alternate;
    filter: drop-shadow(0 0 20px #38BDF8);
}
@keyframes waterMove {
    from {transform:translateY(0) scale(1);}
    to {transform:translateY(-12px) scale(1.12);}
}
</style>
""", unsafe_allow_html=True)

st.caption("Underground Monitoring Robot | Live Simulation")

@st.fragment(run_every="1s")
def humidity_live():

    temperature, humidity, gas = get_sensor_data()
    now = datetime.now(ZoneInfo("Asia/Kolkata"))

    if (
        st.session_state.humidity_last_record is None
        or (now - st.session_state.humidity_last_record).total_seconds() >= 5
    ):
        st.session_state.humidity_history.append({
            "Time": now.strftime("%I:%M:%S %p"),
            "Humidity": humidity
        })

        st.session_state.humidity_history = (
            st.session_state.humidity_history[-30:]
        )

        st.session_state.humidity_last_record = now

    st.markdown(
        f"### 📅 {now.strftime('%d-%m-%Y')} | 🕒 {now.strftime('%I:%M:%S %p')} IST"
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.metric("💧 Current Humidity", f"{humidity}%")

    with col2:
        if humidity > 80:
            st.error("🚨 HIGH HUMIDITY")
        else:
            st.success("✅ NORMAL HUMIDITY")

    st.divider()

    st.subheader("📊 Live Humidity Graph")

    if st.session_state.humidity_history:
        df = pd.DataFrame(st.session_state.humidity_history)
        st.line_chart(
            df.set_index("Time"),
            y="Humidity",
            color="#0284C7"
        )

    if humidity > 80:
        st.error("⚠️ Warning! Humidity exceeds the safe limit.")
    else:
        st.info("Humidity is within the normal range.")

    st.caption(
        "Humidity updates every 5 seconds. "
        "This is a software simulation, not a physical sensor reading."
    )

humidity_live()
