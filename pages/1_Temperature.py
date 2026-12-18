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


# ---------------- FIRE BACKGROUND THEME ----------------

st.markdown("""
<style>

/* Main Background */
.stApp {
    background:
        linear-gradient(
            rgba(3, 10, 25, 0.72),
            rgba(3, 10, 25, 0.65)
        ),
        url("https://images.unsplash.com/photo-1518709268805-4e9042af9f23");

    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

/* Animated Fire Glow */
.stApp::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;

    background:
        radial-gradient(
            ellipse at 10% 100%,
            rgba(255, 30, 0, 0.85),
            transparent 42%
        ),
        radial-gradient(
            ellipse at 90% 100%,
            rgba(255, 80, 0, 0.85),
            transparent 42%
        ),
        radial-gradient(
            ellipse at 50% 100%,
            rgba(255, 150, 0, 0.65),
            transparent 48%
        );

    animation: fireGlow 1.8s ease-in-out infinite alternate;
}

/* Moving Fire Light */
.stApp::after {
    content: "";
    position: fixed;
    left: -10%;
    bottom: -100px;
    width: 120%;
    height: 260px;
    pointer-events: none;
    z-index: 0;

    background:
        radial-gradient(
            ellipse at 20% 100%,
            rgba(255, 60, 0, 0.65),
            transparent 55%
        ),
        radial-gradient(
            ellipse at 50% 100%,
            rgba(255, 180, 0, 0.55),
            transparent 55%
        ),
        radial-gradient(
            ellipse at 80% 100%,
            rgba(255, 40, 0, 0.65),
            transparent 55%
        );

    filter: blur(22px);
    animation: fireMove 3s ease-in-out infinite alternate;
}

@keyframes fireGlow {
    from {
        opacity: 0.45;
        filter: blur(10px);
    }
    to {
        opacity: 1;
        filter: blur(25px);
    }
}

@keyframes fireMove {
    from {
        transform: translateX(-25px) scaleY(0.85);
    }
    to {
        transform: translateX(25px) scaleY(1.2);
    }
}

/* Keep Content Above Background */
.stApp > header {
    background: transparent;
}

[data-testid="stAppViewContainer"],
.stApp .main {
    background: transparent;
    position: relative;
    z-index: 1;
}

/* Header */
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
    box-shadow: 0 5px 25px rgba(255, 90, 0, 0.25);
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

/* Temperature Cards */
[data-testid="stMetric"] {
    background: rgba(255, 255, 255, 0.94);
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #FDBA74;
    box-shadow: 0 4px 18px rgba(255, 90, 0, 0.18);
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


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero-header">
    <h1>🌡️ LIVE TEMPERATURE MONITORING</h1>
    <p>Underground Environmental Monitoring System</p>
    <p>Automatic Temperature Simulation & Safety Alerts</p>
</div>
""", unsafe_allow_html=True)

st.caption("Underground Monitoring Robot | Live Simulation")


# ---------------- LIVE MONITORING ----------------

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
        f"### 📅 {now.strftime('%d-%m-%Y')} | "
        f"🕒 {now.strftime('%I:%M:%S %p')} IST"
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

    # Live Graph
    st.subheader("📊 Live Temperature Graph")

    if st.session_state.temperature_history:

        df = pd.DataFrame(
            st.session_state.temperature_history
        )

        st.line_chart(
            df.set_index("Time"),
            y="Temperature",
            color="#F97316"
        )

    # Alert Information
    if temperature > 40:
        st.error(
            "⚠️ Warning! Temperature exceeds the safe limit."
        )
    else:
        st.info(
            "Temperature is within the normal range."
        )

    st.caption(
        "Temperature updates every 5 seconds. "
        "This is a software simulation, not a physical sensor reading."
    )


temperature_live()
