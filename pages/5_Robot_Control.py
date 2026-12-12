
import streamlit as st
from datetime import datetime
from zoneinfo import ZoneInfo

st.set_page_config(
    page_title="Live Robot Control",
    page_icon="🤖",
    layout="wide"
)

# Initialize Robot State
defaults = {
    "robot_x": 0,
    "robot_y": 0,
    "robot_battery": 100,
    "robot_direction": "STOPPED",
    "robot_status": "IDLE",
    "robot_history": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# Blue Theme
st.markdown("""
<style>
.stApp {
    background-color: #F4F9FF;
}
.hero-header {
    background: linear-gradient(110deg, #102D4D, #087E99);
    padding: 35px 28px;
    border-radius: 20px;
    margin-bottom: 25px;
}
.hero-header h1 {
    color: white !important;
    font-size: 36px !important;
    font-weight: 800 !important;
}
.hero-header p {
    color: #F0F9FF !important;
    font-size: 15px;
}
[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #B9DDF5;
}
[data-testid="stMetricLabel"] {
    color: #075985 !important;
    font-weight: bold;
}
[data-testid="stMetricValue"] {
    color: #0369A1 !important;
}
h2, h3 {
    color: #075985 !important;
}
</style>
""", unsafe_allow_html=True)


# Header
st.markdown("""
<div class="hero-header">
    <h1>🤖 LIVE ROBOT CONTROL</h1>
    <p>Underground Robot Navigation & Control System</p>
    <p>Remote Movement Simulation & Battery Monitoring</p>
</div>
""", unsafe_allow_html=True)


@st.fragment(run_every="1s")
def robot_live():

    now = datetime.now(ZoneInfo("Asia/Kolkata"))

    st.markdown(
        f"### 📅 {now.strftime('%d-%m-%Y')} | "
        f"🕒 {now.strftime('%I:%M:%S %p')} IST"
    )

    st.divider()

    # Robot Metrics
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "🔋 Battery Level",
            f"{st.session_state.robot_battery}%"
        )

    with col2:
        st.metric(
            "📍 X Position",
            st.session_state.robot_x
        )

    with col3:
        st.metric(
            "📍 Y Position",
            st.session_state.robot_y
        )

    if st.session_state.robot_battery <= 0:
        st.error("🔋 Battery Empty! Robot movement disabled.")
        st.session_state.robot_status = "LOW BATTERY"

    st.divider()

    # Direction Controls
    st.subheader("🎮 Robot Direction Control")

    c1, c2, c3 = st.columns(3)

    with c2:
        if st.button("⬆️ FORWARD", use_container_width=True):
            if st.session_state.robot_battery > 0:
                st.session_state.robot_y += 1
                st.session_state.robot_direction = "FORWARD"
                st.session_state.robot_status = "MOVING"
                st.session_state.robot_battery = max(
                    0, st.session_state.robot_battery - 1
                )
                st.session_state.robot_history.append(
                    f"{now.strftime('%I:%M:%S %p')} - FORWARD"
                )

    c1, c2, c3 = st.columns(3)

    with c1:
        if st.button("⬅️ LEFT", use_container_width=True):
            if st.session_state.robot_battery > 0:
                st.session_state.robot_x -= 1
                st.session_state.robot_direction = "LEFT"
                st.session_state.robot_status = "MOVING"
                st.session_state.robot_battery = max(
                    0, st.session_state.robot_battery - 1
                )
                st.session_state.robot_history.append(
                    f"{now.strftime('%I:%M:%S %p')} - LEFT"
                )

    with c2:
        if st.button("🛑 STOP", use_container_width=True):
            st.session_state.robot_direction = "STOPPED"
            st.session_state.robot_status = "STOPPED"

    with c3:
        if st.button("➡️ RIGHT", use_container_width=True):
            if st.session_state.robot_battery > 0:
                st.session_state.robot_x += 1
                st.session_state.robot_direction = "RIGHT"
                st.session_state.robot_status = "MOVING"
                st.session_state.robot_battery = max(
                    0, st.session_state.robot_battery - 1
                )
                st.session_state.robot_history.append(
                    f"{now.strftime('%I:%M:%S %p')} - RIGHT"
                )

    c1, c2, c3 = st.columns(3)

    with c2:
        if st.button("⬇️ BACKWARD", use_container_width=True):
            if st.session_state.robot_battery > 0:
                st.session_state.robot_y -= 1
                st.session_state.robot_direction = "BACKWARD"
                st.session_state.robot_status = "MOVING"
                st.session_state.robot_battery = max(
                    0, st.session_state.robot_battery - 1
                )
                st.session_state.robot_history.append(
                    f"{now.strftime('%I:%M:%S %p')} - BACKWARD"
                )

    st.divider()

    # Current Status
    st.subheader("📡 Robot Live Status")

    st.write("Direction:", st.session_state.robot_direction)
    st.write("Robot Status:", st.session_state.robot_status)

    st.progress(st.session_state.robot_battery / 100)

    # Movement History
    st.subheader("📋 Movement History")

    if st.session_state.robot_history:
        for item in reversed(st.session_state.robot_history[-10:]):
            st.write("•", item)
    else:
        st.info("No robot movement recorded yet.")

    st.caption(
        "Robot controls are simulated in software. "
        "No physical robot or motors are connected."
    )


robot_live()
