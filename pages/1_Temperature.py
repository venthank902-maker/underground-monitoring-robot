
import streamlit as st
import pandas as pd
from datetime import datetime
from zoneinfo import ZoneInfo
from sensors import get_sensor_data, get_live_datetime

def get_live_datetime():

    return datetime.now(
        ZoneInfo("Asia/Kolkata")
    ).strftime("%d-%m-%Y | %I:%M:%S %p")

st.set_page_config(
    page_title="Live Temperature Monitoring",
    page_icon="🌡️",
    layout="wide"
)

if "temperature_history" not in st.session_state:
    st.session_state.temperature_history = []

if "temperature_last_record" not in st.session_state:
    st.session_state.temperature_last_record = None


st.markdown("""
<style>
.hero-header {
    background: linear-gradient(
        110deg,
        #102D4D 0%,
        #087E99 100%
    );
    padding: 35px 28px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 5px 18px rgba(0, 60, 100, 0.18);
}

.hero-header h1 {
    color: white !important;
    font-size: 36px !important;
    font-weight: 800 !important;
    margin: 0 0 18px 0;
}

.hero-header p {
    color: #F0F9FF !important;
    font-size: 15px;
    margin: 12px 0;
}
</style>

<div class="hero-header">
    <h1>🌡️ LIVE TEMPERATURE MONITORING</h1>
    <p>Underground Environmental Monitoring System</p>
    <p>Automatic Temperature Simulation & Safety Alerts</p>
</div>
""", unsafe_allow_html=True)


st.markdown(
    '<div class="main-title">🌡️ Live Temperature Monitoring</div>',
    unsafe_allow_html=True
)

st.caption("Underground Monitoring Robot | Live Simulation")

@st.fragment(run_every="1s")
def temperature_live():

    temperature, humidity, gas = get_sensor_data()

    now = datetime.now(ZoneInfo("Asia/Kolkata"))

    if (
        st.session_state.temperature_last_record is None
        or (now - st.session_state.temperature_last_record).total_seconds() >= 5
    ):
        st.session_state.temperature_history.append({
            "Time": now.strftime("%H:%M:%S"),
            "Temperature": temperature
        })

        st.session_state.temperature_history = (
            st.session_state.temperature_history[-30:]
        )

        st.session_state.temperature_last_record = now

    st.markdown(
        f"**📅 Live Date & Time (IST):** {get_live_datetime()}"
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "🌡️ Current Temperature",
            f"{temperature} °C"
        )

    with col2:
        if temperature > 40:
            st.error("🚨 HIGH TEMPERATURE")
        else:
            st.success("✅ NORMAL TEMPERATURE")

    st.divider()

    st.subheader("📊 Live Temperature Graph")

    if st.session_state.temperature_history:
        df = pd.DataFrame(
            st.session_state.temperature_history
        )
        st.line_chart(
            df.set_index("Time"),
            y="Temperature"
        )

    st.info(
        "Temperature values update automatically every 5 seconds. "
        "This is a software simulation, not a physical sensor reading."
    )

temperature_live()
