
import streamlit as st
import pandas as pd
from datetime import datetime
from zoneinfo import ZoneInfo
from sensors import get_sensor_data

st.set_page_config(
    page_title="Live Alert Monitoring",
    page_icon="🚨",
    layout="wide"
)

# Initialize History
if "alert_history" not in st.session_state:
    st.session_state.alert_history = []

if "alert_last_record" not in st.session_state:
    st.session_state.alert_last_record = None


# Red Theme
st.markdown("""
<style>
.stApp {
    background-color: #FFF5F5;
}

.hero-header {
    background: linear-gradient(
        110deg,
        #5B101B 0%,
        #DC2626 100%
    );
    padding: 35px 28px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 5px 18px rgba(180, 0, 0, 0.18);
}

.hero-header h1 {
    color: white !important;
    font-size: 36px !important;
    font-weight: 800 !important;
    margin: 0 0 18px 0;
}

.hero-header p {
    color: #FEE2E2 !important;
    font-size: 15px;
    margin: 12px 0;
}

[data-testid="stMetric"] {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #FECACA;
    box-shadow: 0 4px 12px rgba(180, 0, 0, 0.08);
}

[data-testid="stMetricLabel"] {
    color: #991B1B !important;
    font-weight: bold;
}

[data-testid="stMetricValue"] {
    color: #DC2626 !important;
    font-weight: bold;
}

h2, h3 {
    color: #991B1B !important;
}
</style>
""", unsafe_allow_html=True)


# Red Header
st.markdown("""
<div class="hero-header">
    <h1>🚨 LIVE ALERT MONITORING SYSTEM</h1>
    <p>Underground Robot – Emergency & Safety Monitoring</p>
    <p>Automatic Hazard Detection & Warning System</p>
</div>
""", unsafe_allow_html=True)

st.caption("Underground Monitoring Robot | Live Safety Simulation")


# Live Alert Monitoring
@st.fragment(run_every="1s")
def alert_live():

    temperature, humidity, gas_level = get_sensor_data()

    now = datetime.now(ZoneInfo("Asia/Kolkata"))

    # Safety Conditions
    temp_danger = temperature > 40
    humidity_danger = humidity > 80
    gas_danger = gas_level > 70

    # Save History Every 5 Seconds
    if (
        st.session_state.alert_last_record is None
        or (now - st.session_state.alert_last_record).total_seconds() >= 5
    ):
        st.session_state.alert_history.append({
            "Time": now.strftime("%I:%M:%S %p"),
            "Temperature": temperature,
            "Humidity": humidity,
            "Gas Level": gas_level
        })

        st.session_state.alert_history = (
            st.session_state.alert_history[-30:]
        )

        st.session_state.alert_last_record = now

    # Live Date and Time
    st.markdown(
        f"### 📅 {now.strftime('%d-%m-%Y')} | "
        f"🕒 {now.strftime('%I:%M:%S %p')} IST"
    )

    st.divider()

    # Current Sensor Values
    st.subheader("📊 Live Environmental Status")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "🌡️ Temperature",
            f"{temperature} °C"
        )

        if temp_danger:
            st.error("HIGH TEMPERATURE")
        else:
            st.success("NORMAL")

    with col2:
        st.metric(
            "💧 Humidity",
            f"{humidity} %"
        )

        if humidity_danger:
            st.error("HIGH HUMIDITY")
        else:
            st.success("NORMAL")

    with col3:
        st.metric(
            "☁️ Gas Level",
            f"{gas_level} %"
        )

        if gas_danger:
            st.error("HIGH GAS")
        else:
            st.success("SAFE")

    st.divider()

    # Overall Alert Status
    st.subheader("🚨 Overall Safety Status")

    danger_count = sum([
        temp_danger,
        humidity_danger,
        gas_danger
    ])

    if danger_count > 0:

        st.error(
            f"🚨 WARNING! {danger_count} safety condition(s) detected."
        )

        if temp_danger:
            st.error("🌡️ Temperature exceeds 40°C.")

        if humidity_danger:
            st.error("💧 Humidity exceeds 80%.")

        if gas_danger:
            st.error("☁️ Gas level exceeds 70%.")

    else:
        st.success(
            "✅ ALL SYSTEMS NORMAL – No simulated hazards detected."
        )

    st.divider()

    # Live Graph
    st.subheader("📈 Live Environmental Monitoring Graph")

    history = st.session_state.alert_history

    valid_history = [
        item for item in history
        if isinstance(item, dict)
        and all(
            key in item for key in [
                "Time", "Temperature",
                "Humidity", "Gas Level"
            ]
        )
    ]

    if valid_history:

        df = pd.DataFrame(valid_history)

        st.line_chart(
            df.set_index("Time"),
            height=350
        )

    else:
        st.info("Collecting live monitoring data...")

    st.divider()

    # Safety Summary
    st.subheader("🛡️ Safety Summary")

    if danger_count == 0:
        st.success("Robot Environment Status: SAFE")
    else:
        st.error("Robot Environment Status: HAZARD DETECTED")

    st.caption(
        "Values update every 5 seconds. "
        "This is a software simulation, not physical sensor data. "
        "Thresholds are configured for project demonstration."
    )


alert_live()
