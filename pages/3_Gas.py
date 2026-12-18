
import streamlit as st
import pandas as pd
from datetime import datetime
from zoneinfo import ZoneInfo
from sensors import get_sensor_data

st.set_page_config(
    page_title="Live Gas Monitoring",
    page_icon="🔥",
    layout="wide"
)

if "gas_history" not in st.session_state:
    st.session_state.gas_history = []

if "gas_last_record" not in st.session_state:
    st.session_state.gas_last_record = None

st.markdown("""
<style>
.stApp {
    background-color: #FFF8F4;
}
.hero-header {
    background: linear-gradient(110deg, #7F1D1D, #EA580C);
    padding: 35px 28px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 5px 18px rgba(150,40,0,0.18);
}
.hero-header h1 {
    color: white !important;
    font-size: 36px !important;
    font-weight: 800 !important;
}
.hero-header p {
    color: #FFF7ED !important;
}
[data-testid="stMetric"] {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #FED7AA;
    box-shadow: 0 4px 12px rgba(150,60,0,0.08);
}
[data-testid="stMetricLabel"] {
    color: #9A3412 !important;
    font-weight: bold;
}
[data-testid="stMetricValue"] {
    color: #C2410C !important;
    font-weight: bold;
}
h2, h3 {
    color: #9A3412 !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-header">
    <h1>🔥 LIVE GAS MONITORING</h1>
    <p>Underground Environmental Monitoring System</p>
    <p>Gas Level Simulation & Hazard Detection</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="text-align:center;padding:20px;">
    <div class="gas-animation">🔥</div>
    <h3 style="color:#EA580C !important;">
        GAS LEVEL MONITORING SYSTEM
    </h3>
</div>

<style>
.gas-animation {
    font-size:110px;
    display:inline-block;
    animation: gasFlicker 0.8s infinite alternate;
    filter: drop-shadow(0 0 18px orange);
}
@keyframes gasFlicker {
    0% {transform:scale(1) rotate(-4deg);}
    100% {transform:scale(1.15) rotate(4deg);}
}
</style>
""", unsafe_allow_html=True)

st.caption("Underground Monitoring Robot | Live Simulation")

@st.fragment(run_every="1s")
def gas_live():

    temperature, humidity, gas = get_sensor_data()
    now = datetime.now(ZoneInfo("Asia/Kolkata"))

    if (
        st.session_state.gas_last_record is None
        or (now - st.session_state.gas_last_record).total_seconds() >= 5
    ):
        st.session_state.gas_history.append({
            "Time": now.strftime("%I:%M:%S %p"),
            "Gas Level": gas
        })

        st.session_state.gas_history = (
            st.session_state.gas_history[-30:]
        )

        st.session_state.gas_last_record = now

    st.markdown(
        f"### 📅 {now.strftime('%d-%m-%Y')} | 🕒 {now.strftime('%I:%M:%S %p')} IST"
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.metric("🔥 Current Gas Level", f"{gas}%")

    with col2:
        if gas > 70:
            st.error("🚨 HIGH GAS LEVEL")
        else:
            st.success("✅ NORMAL GAS LEVEL")

    st.divider()

    st.subheader("📊 Live Gas Level Graph")

    if st.session_state.gas_history:
        df = pd.DataFrame(st.session_state.gas_history)

        st.line_chart(
            df.set_index("Time"),
            y="Gas Level",
            color="#EA580C"
        )

    if gas > 70:
        st.error("⚠️ Warning! Gas level exceeds the safety threshold.")
    else:
        st.info("Gas level is within the normal range.")

    st.caption(
        "Gas level updates every 5 seconds. "
        "This is a simulated generic gas indicator, "
        "not a real gas concentration measurement."
    )

gas_live()
