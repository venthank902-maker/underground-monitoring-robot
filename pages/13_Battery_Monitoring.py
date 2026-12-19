
import streamlit as st
import pandas as pd
import random
from datetime import datetime
from zoneinfo import ZoneInfo

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Battery Monitoring",
    page_icon="🔋",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "battery_level" not in st.session_state:
    st.session_state.battery_level = 100.0

if "battery_history" not in st.session_state:
    st.session_state.battery_history = []

if "battery_running" not in st.session_state:
    st.session_state.battery_running = True

if "battery_last_record" not in st.session_state:
    st.session_state.battery_last_record = datetime.now(
        ZoneInfo("Asia/Kolkata")
    )

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

.stApp {
    background: #f2f8ff;
}

.battery-hero {
    background: linear-gradient(120deg, #102c4c, #087e9b);
    padding: 45px 30px;
    border-radius: 22px;
    color: white;
    margin: 20px 0 30px 0;
    box-shadow: 0 8px 25px rgba(0,0,0,0.15);
}

.battery-hero h1 {
    font-size: 35px;
    font-weight: 800;
}

.battery-box {
    background: linear-gradient(145deg, #092b48, #075b78);
    padding: 35px;
    border-radius: 22px;
    text-align: center;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.15);
}

.battery-icon {
    font-size: 100px;
    animation: batteryPulse 2s infinite;
}

@keyframes batteryPulse {
    0% { transform: scale(1); }
    50% { transform: scale(1.08); }
    100% { transform: scale(1); }
}

.status-box {
    background: white;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    box-shadow: 0 3px 12px rgba(0,0,0,0.08);
    margin-bottom: 15px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<div class="battery-hero">
    <h1>🔋 BATTERY MONITORING SYSTEM</h1>
    <p>Underground Monitoring Robot</p>
    <p>Live Battery Level & Power Status Monitoring</p>
</div>
""", unsafe_allow_html=True)


# ---------------- LIVE BATTERY FUNCTION ----------------
@st.fragment(run_every="2s")
def battery_monitor():

    if st.session_state.battery_running:

        # Software battery simulation
        st.session_state.battery_level = max(
            0,
            st.session_state.battery_level - random.uniform(0.05, 0.20)
        )

    battery = round(st.session_state.battery_level, 1)

    # Battery status
    if battery > 70:
        status = "GOOD"
        status_color = "#16a34a"
        icon = "🟢"
    elif battery > 30:
        status = "MEDIUM"
        status_color = "#eab308"
        icon = "🟡"
    elif battery > 15:
        status = "LOW"
        status_color = "#f97316"
        icon = "🟠"
    else:
        status = "CRITICAL"
        status_color = "#dc2626"
        icon = "🔴"

    # ---------------- BATTERY ANIMATION ----------------
    st.markdown(f"""
    <div class="battery-box">
        <div class="battery-icon">🔋</div>
        <h1 style="font-size:55px;">{battery}%</h1>
        <h2>BATTERY LEVEL</h2>
        <h3 style="color:{status_color};">{icon} {status}</h3>
        <p>Live Battery Monitoring Simulation</p>
    </div>
    """, unsafe_allow_html=True)

    # ---------------- METRICS ----------------
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Battery Percentage", f"{battery}%")

    with col2:
        st.metric(
            "Estimated Voltage",
            f"{round(10.5 + (battery / 100) * 2.1, 2)} V"
        )

    with col3:
        st.metric("Battery Status", status)

    st.progress(int(battery), text=f"Battery Capacity: {battery}%")

    # ---------------- ALERT ----------------
    if battery <= 15:
        st.error("🚨 CRITICAL BATTERY! Robot needs charging.")
    elif battery <= 30:
        st.warning("⚠️ Battery is low. Charging is recommended.")
    else:
        st.success("✅ Battery level is normal.")

    # ---------------- HISTORY ----------------
    now = datetime.now(ZoneInfo("Asia/Kolkata"))

    if (
        not st.session_state.battery_history
        or (now - st.session_state.battery_last_record).total_seconds() >= 5
    ):
        st.session_state.battery_history.append({
            "Time": now.strftime("%H:%M:%S"),
            "Battery Level (%)": battery
        })

        st.session_state.battery_history = (
            st.session_state.battery_history[-50:]
        )

        st.session_state.battery_last_record = now

    # ---------------- GRAPH ----------------
    st.subheader("📊 Battery Level History")

    if st.session_state.battery_history:
        df = pd.DataFrame(st.session_state.battery_history)
        st.line_chart(
            df.set_index("Time"),
            y="Battery Level (%)"
        )

    # ---------------- CONTROLS ----------------
    st.subheader("⚙️ Battery Controls")

    c1, c2, c3 = st.columns(3)

    with c1:
        if st.button("▶️ Start Monitoring", use_container_width=True):
            st.session_state.battery_running = True
            st.rerun(scope="fragment")

    with c2:
        if st.button("⏸️ Pause Monitoring", use_container_width=True):
            st.session_state.battery_running = False
            st.rerun(scope="fragment")

    with c3:
        if st.button("🔌 Recharge Battery", use_container_width=True):
            st.session_state.battery_level = 100.0
            st.session_state.battery_running = True
            st.session_state.battery_history = []
            st.session_state.battery_last_record = datetime.now(
                ZoneInfo("Asia/Kolkata")
            )
            st.rerun(scope="fragment")


battery_monitor()

# ---------------- FOOTER ----------------
st.caption(
    "Note: Battery values are software-generated simulation data. "
    "No physical battery sensor is connected."
)
