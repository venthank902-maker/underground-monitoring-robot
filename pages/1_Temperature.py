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

# Realistic Fire Animation
st.markdown("""
<div class="fire-scene">
    <div class="fire-title">🔥 TEMPERATURE HEAT ZONE</div>
    <div class="fire">
        <div class="flame flame-one"></div>
        <div class="flame flame-two"></div>
        <div class="flame flame-three"></div>
        <div class="flame flame-four"></div>
        <div class="flame flame-five"></div>
        <div class="fire-core"></div>
    </div>
    <p class="fire-caption">LIVE HEAT VISUALIZATION</p>
</div>

<style>
.fire-scene {
    text-align: center;
    padding: 20px;
}

.fire-title {
    color: #f97316;
    font-size: 22px;
    font-weight: bold;
    margin-bottom: 10px;
}

.fire {
    position: relative;
    width: 240px;
    height: 180px;
    margin: 15px auto;
    filter: drop-shadow(0 0 15px #ff5a00);
}

.flame {
    position: absolute;
    bottom: 15px;
    width: 65px;
    height: 125px;
    border-radius: 50% 50% 25% 25%;
    clip-path: polygon(
        50% 0%, 65% 25%, 100% 55%,
        85% 100%, 15% 100%, 0% 55%, 35% 25%
    );
    background: linear-gradient(
        to top, #ff2500, #ff7200, #ffd000
    );
    transform-origin: bottom center;
    animation: flameMove 0.65s infinite alternate;
}

.flame-one { left: 10px; height: 105px; }
.flame-two { left: 50px; height: 145px; animation-delay: .2s; }
.flame-three { left: 90px; height: 120px; animation-delay: .1s; }
.flame-four { left: 130px; height: 150px; animation-delay: .3s; }
.flame-five { left: 170px; height: 110px; animation-delay: .15s; }

.fire-core {
    position: absolute;
    bottom: 15px;
    left: 75px;
    width: 90px;
    height: 65px;
    border-radius: 50% 50% 25% 25%;
    background: radial-gradient(
        ellipse, #fff9b0, #ffd000, #ff7200
    );
    filter: blur(8px);
    animation: coreGlow .5s infinite alternate;
}

@keyframes flameMove {
    from {
        transform: scaleY(.85) rotate(-5deg);
    }
    to {
        transform: scaleY(1.15) rotate(5deg);
    }
}

@keyframes coreGlow {
    from { opacity: .65; transform: scale(.9); }
    to { opacity: 1; transform: scale(1.12); }
}

.fire-caption {
    color: #f97316;
    font-weight: bold;
    letter-spacing: 2px;
}
</style>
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
