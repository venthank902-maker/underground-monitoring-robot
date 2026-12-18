
import streamlit as st
import pandas as pd
from datetime import datetime
from zoneinfo import ZoneInfo
from sensors import get_sensor_data

st.set_page_config(
    page_title="Environmental Alert Monitoring",
    page_icon="🚨",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #FFF7F7;
}
.hero-header {
    background: linear-gradient(110deg, #7F1D1D, #DC2626);
    padding: 35px 28px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 5px 18px rgba(150,0,0,0.18);
}
.hero-header h1 {
    color: white !important;
    font-size: 36px !important;
    font-weight: 800 !important;
}
.hero-header p {
    color: #FEE2E2 !important;
}
[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #FECACA;
    box-shadow: 0 4px 12px rgba(150,0,0,0.07);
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

st.markdown("""
<div class="hero-header">
    <h1>🚨 ENVIRONMENTAL ALERT MONITORING</h1>
    <p>Underground Monitoring Robot</p>
    <p>Automatic Hazard Detection & Safety Status</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="text-align:center;padding:15px;">
    <div class="alert-animation">🚨</div>
    <h3 style="color:#DC2626 !important;">
        SMART ENVIRONMENTAL ALERT SYSTEM
    </h3>
</div>

<style>
.alert-animation {
    font-size:95px;
    display:inline-block;
    animation: alertPulse 0.8s infinite alternate;
}
@keyframes alertPulse {
    from {transform:scale(1);opacity:0.75;}
    to {transform:scale(1.15);opacity:1;}
}
</style>
""", unsafe_allow_html=True)

st.caption("Underground Monitoring Robot | Live Simulation")

if "alert_history" not in st.session_state:
    st.session_state.alert_history = []

if "alert_last_record" not in st.session_state:
    st.session_state.alert_last_record = None


@st.fragment(run_every="1s")
def alert_live():

    temperature, humidity, gas = get_sensor_data()
    now = datetime.now(ZoneInfo("Asia/Kolkata"))

    # Threshold checking
    temp_danger = temperature > 40
    humidity_danger = humidity > 80
    gas_danger = gas > 70

    danger_count = sum([
        temp_danger,
        humidity_danger,
        gas_danger
    ])

    if danger_count == 0:
        overall_status = "NORMAL"
    elif danger_count == 1:
        overall_status = "WARNING"
    else:
        overall_status = "CRITICAL"

    # Save alert history every 5 seconds
    if (
        st.session_state.alert_last_record is None
        or (now - st.session_state.alert_last_record).total_seconds() >= 5
    ):
        st.session_state.alert_history.append({
            "Time": now.strftime("%I:%M:%S %p"),
            "Temperature": temperature,
            "Humidity": humidity,
            "Gas Level": gas,
            "Status": overall_status
        })

        st.session_state.alert_history = (
            st.session_state.alert_history[-30:]
        )

        st.session_state.alert_last_record = now

    st.markdown(
        f"### 📅 {now.strftime('%d-%m-%Y')} | 🕒 {now.strftime('%I:%M:%S %p')} IST"
    )

    st.divider()

    # Overall status
    if overall_status == "NORMAL":
        st.success("✅ SYSTEM STATUS: NORMAL")
        st.write("All simulated environmental values are within limits.")

    elif overall_status == "WARNING":
        st.warning("⚠️ SYSTEM STATUS: WARNING")
        st.write("One environmental parameter exceeds its threshold.")

    else:
        st.error("🚨 SYSTEM STATUS: CRITICAL")
        st.write("Multiple environmental parameters exceed their thresholds.")

    st.metric("🚨 Active Hazard Parameters", danger_count)

    st.divider()

    st.subheader("🌍 Environmental Sensor Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("🌡️ Temperature", f"{temperature} °C")
        if temp_danger:
            st.error("HIGH TEMPERATURE")
        else:
            st.success("NORMAL")

    with col2:
        st.metric("💧 Humidity", f"{humidity}%")
        if humidity_danger:
            st.error("HIGH HUMIDITY")
        else:
            st.success("NORMAL")

    with col3:
        st.metric("🔥 Gas Level", f"{gas}%")
        if gas_danger:
            st.error("HIGH GAS LEVEL")
        else:
            st.success("NORMAL")

    st.divider()

    st.subheader("📋 Alert Details")

    if temp_danger:
        st.error("🌡️ Temperature exceeds 40°C.")

    if humidity_danger:
        st.error("💧 Humidity exceeds 80%.")

    if gas_danger:
        st.error("🔥 Gas level exceeds 70%.")

    if danger_count == 0:
        st.info("No active environmental alerts.")

    st.divider()

    st.subheader("📊 Environmental Monitoring History")

    if st.session_state.alert_history:
        df = pd.DataFrame(st.session_state.alert_history)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇️ Download Alert Report",
            data=csv,
            file_name="environmental_alert_report.csv",
            mime="text/csv"
        )

    st.caption(
        "Values update every 5 seconds. "
        "This is a software simulation, not physical sensor data. "
        "Alert history is stored in the current Streamlit session."
    )


alert_live()
