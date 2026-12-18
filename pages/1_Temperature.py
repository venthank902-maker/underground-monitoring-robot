import streamlit as st
import pandas as pd
import random
from datetime import datetime
from zoneinfo import ZoneInfo
from sensors import get_sensor_data

st.set_page_config(
    page_title="Live Temperature Monitoring",
    page_icon="🌡️",
    layout="wide"
)

# Initialize history
if "temperature_history" not in st.session_state:
    st.session_state.temperature_history = []

if "temperature_last_record" not in st.session_state:
    st.session_state.temperature_last_record = None


# Blue Theme
st.markdown("""
<style>
.stApp {
    background-color: #F4F9FF;
}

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

[data-testid="stMetric"] {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #B9DDF5;
    box-shadow: 0 4px 12px rgba(0, 80, 150, 0.08);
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


# Header
st.markdown("""
<div class="hero-header">
    <h1>🌡️ LIVE TEMPERATURE MONITORING</h1>
    <p>Underground Environmental Monitoring System</p>
    <p>Automatic Temperature Simulation & Safety Alerts</p>
</div>
""", unsafe_allow_html=True)

# ANIME POWER FIRE ANIMATION
st.markdown("""
<style>

.power-fire {
    position: fixed;
    top: 38%;
    left: -100%;
    width: 100%;
    height: 180px;
    z-index: 999;
    pointer-events: none;
    animation: fireAttack 4s ease-in-out infinite;
}

.fire-core {
    position: absolute;
    top: 45%;
    left: 0;
    width: 100%;
    height: 55px;
    background:
      radial-gradient(ellipse at center,
        white 0%,
        #fff176 15%,
        #ff9800 35%,
        #ff3d00 55%,
        transparent 75%);
    filter: blur(9px);
    transform: skewX(-18deg);
}

.fire-wave {
    position: absolute;
    top: 15%;
    left: 0;
    width: 100%;
    height: 100px;
    background:
      radial-gradient(ellipse at center,
        transparent 20%,
        #ffeb3b 30%,
        #ff5722 45%,
        transparent 70%);
    filter: blur(13px);
    transform: skewX(-25deg);
}

.fire-sparks {
    position: absolute;
    top: 20%;
    left: 10%;
    width: 80%;
    height: 100px;
    background-image:
      radial-gradient(circle, #fff 2px, transparent 4px),
      radial-gradient(circle, #ffeb3b 3px, transparent 5px),
      radial-gradient(circle, #ff5722 2px, transparent 4px);
    background-size: 45px 35px, 65px 45px, 35px 55px;
    animation: sparksMove 0.5s linear infinite;
}

@keyframes fireAttack {
    0% {
        left: -110%;
        opacity: 0;
        transform: scale(0.5);
    }
    15% {
        opacity: 1;
        transform: scale(1.4);
    }
    60% {
        opacity: 1;
        transform: scale(1.2);
    }
    100% {
        left: 110%;
        opacity: 0;
        transform: scale(0.7);
    }
}

@keyframes sparksMove {
    from { background-position: 0 0, 0 0, 0 0; }
    to { background-position: 100px -50px, 80px 40px, 60px -30px; }
}

</style>

<div class="power-fire">
    <div class="fire-wave"></div>
    <div class="fire-core"></div>
    <div class="fire-sparks"></div>
</div>
""", unsafe_allow_html=True)

st.caption("Underground Monitoring Robot | Live Simulation")


# Live Monitoring
@st.fragment(run_every="1s")
def temperature_live():

    temperature, humidity, gas = get_sensor_data()

    now = datetime.now(ZoneInfo("Asia/Kolkata"))

    # Save graph data every 5 seconds
    if (
        st.session_state.temperature_last_record is None
        or (now - st.session_state.temperature_last_record).total_seconds() >= 5
    ):
        st.session_state.temperature_history.append({
            "Time": now.strftime("%I:%M:%S %p"),
            "Temperature": temperature
        })

        st.session_state.temperature_history = (
            st.session_state.temperature_history[-30:]
        )

        st.session_state.temperature_last_record = now

    # Live Date and Time
    st.markdown(
        f"### 📅 {now.strftime('%d-%m-%Y')}  |  🕒 {now.strftime('%I:%M:%S %p')} IST"
    )

    st.divider()

    # Temperature and Status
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

    # Graph
    st.subheader("📊 Live Temperature Graph")

    if st.session_state.temperature_history:

        df = pd.DataFrame(
            st.session_state.temperature_history
        )

        st.line_chart(
            df.set_index("Time"),
            y="Temperature",
            color="#0284C7"
        )

    # Alert Information
    if temperature > 40:
        st.error("⚠️ Warning! Temperature exceeds the safe limit.")

    else:
        st.info(
            "Temperature is within the normal range."
        )

    st.caption(
        "Temperature updates every 5 seconds. "
        "This is a software simulation, not a physical sensor reading."
    )


temperature_live()
