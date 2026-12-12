
import streamlit as st
import pandas as pd
from datetime import datetime
from zoneinfo import ZoneInfo
from sensors import get_sensor_data, get_live_datetime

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
.main-title {
    font-size: 34px;
    font-weight: bold;
    color: #1596C5;
}
.status-box {
    padding: 15px;
    border-radius: 12px;
    background: rgba(30, 150, 200, 0.10);
}
</style>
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
