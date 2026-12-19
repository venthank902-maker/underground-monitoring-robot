
import streamlit as st
import pandas as pd
import random
from datetime import datetime
from zoneinfo import ZoneInfo

st.set_page_config(
    page_title="Live Obstacle Detection",
    page_icon="🚧",
    layout="wide"
)

# Initialize History
if "obstacle_history" not in st.session_state:
    st.session_state.obstacle_history = []

if "obstacle_last_record" not in st.session_state:
    st.session_state.obstacle_last_record = None

if "obstacle_distance" not in st.session_state:
    st.session_state.obstacle_distance = 100

if "obstacle_running" not in st.session_state:
    st.session_state.obstacle_running = True


# Blue Theme + 3D Animation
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

/* 3D OBSTACLE ANIMATION */
.obstacle-scene {
    width: 100%;
    height: 340px;
    background: radial-gradient(
        circle at center,
        #164E70 0%,
        #0B2945 65%,
        #071B32 100%
    );
    border-radius: 22px;
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    overflow: hidden;
    perspective: 800px;
    margin: 20px 0;
    box-shadow: 0 8px 25px rgba(0, 50, 90, 0.2);
}

.scanner-ring {
    width: 230px;
    height: 230px;
    border: 2px solid rgba(56, 189, 248, 0.6);
    border-radius: 50%;
    position: absolute;
    transform: rotateX(65deg);
    animation: scannerPulse 2s infinite ease-in-out;
    box-shadow: 0 0 20px #0EA5E9;
}

.scanner-ring.second {
    width: 170px;
    height: 170px;
    animation-delay: 0.5s;
}

.scanner-ring.third {
    width: 110px;
    height: 110px;
    animation-delay: 1s;
}

.obstacle-cube {
    width: 90px;
    height: 90px;
    position: relative;
    transform-style: preserve-3d;
    animation: rotateObstacle 5s infinite linear;
    z-index: 2;
}

.cube-face {
    position: absolute;
    width: 90px;
    height: 90px;
    background: linear-gradient(135deg, #F97316, #DC2626);
    border: 2px solid #FDBA74;
    box-shadow: inset 0 0 20px rgba(255,255,255,0.25);
    opacity: 0.95;
}

.cube-front {
    transform: translateZ(45px);
}

.cube-back {
    transform: rotateY(180deg) translateZ(45px);
}

.cube-right {
    transform: rotateY(90deg) translateZ(45px);
}

.cube-left {
    transform: rotateY(-90deg) translateZ(45px);
}

.cube-top {
    transform: rotateX(90deg) translateZ(45px);
}

.cube-bottom {
    transform: rotateX(-90deg) translateZ(45px);
}

.obstacle-label {
    position: absolute;
    bottom: 25px;
    color: #BAE6FD;
    font-size: 17px;
    font-weight: bold;
    letter-spacing: 2px;
    text-align: center;
    width: 100%;
}

.scanner-line {
    width: 260px;
    height: 2px;
    background: #38BDF8;
    position: absolute;
    box-shadow: 0 0 15px #38BDF8;
    animation: scanMove 3s infinite ease-in-out alternate;
}

@keyframes rotateObstacle {
    0% {
        transform: rotateX(0deg) rotateY(0deg);
    }
    100% {
        transform: rotateX(360deg) rotateY(360deg);
    }
}

@keyframes scannerPulse {
    0%, 100% {
        opacity: 0.4;
        scale: 0.85;
    }
    50% {
        opacity: 1;
        scale: 1.1;
    }
}

@keyframes scanMove {
    0% {
        transform: translateY(-110px);
        opacity: 0.2;
    }
    100% {
        transform: translateY(110px);
        opacity: 1;
    }
}
</style>
""", unsafe_allow_html=True)


# Header
st.markdown("""
<div class="hero-header">
<h1>🚧 LIVE OBSTACLE DETECTION</h1>
<p>Underground Robot Obstacle Monitoring System</p>
<p>Automatic Distance Simulation & Collision Alerts</p>
</div>
""", unsafe_allow_html=True)


# 3D OBSTACLE ANIMATION
st.markdown("""
<div class="obstacle-scene">
<div class="scanner-ring"></div>
<div class="scanner-ring second"></div>
<div class="scanner-ring third"></div>
<div class="scanner-line"></div>

<div class="obstacle-cube">
<div class="cube-face cube-front"></div>
<div class="cube-face cube-back"></div>
<div class="cube-face cube-right"></div>
<div class="cube-face cube-left"></div>
<div class="cube-face cube-top"></div>
<div class="cube-face cube-bottom"></div>
</div>

<div class="obstacle-label">
3D OBSTACLE SCANNING SYSTEM
</div>
</div>
""", unsafe_allow_html=True)


# Live Obstacle Detection
@st.fragment(run_every="1s")
def obstacle_live():

    now = datetime.now(ZoneInfo("Asia/Kolkata"))

    # Generate new simulated distance every 3 seconds
    if (
        st.session_state.obstacle_running
        and (
            st.session_state.obstacle_last_record is None
            or (now - st.session_state.obstacle_last_record).total_seconds() >= 3
        )
    ):
        distance = random.randint(5, 150)

        st.session_state.obstacle_distance = distance

        st.session_state.obstacle_history.append({
            "Time": now.strftime("%I:%M:%S %p"),
            "Distance": distance
        })

        st.session_state.obstacle_history = (
            st.session_state.obstacle_history[-30:]
        )

        st.session_state.obstacle_last_record = now

    distance = st.session_state.obstacle_distance

    # Live Date & Time
    st.markdown(
        f"### 📅 {now.strftime('%d-%m-%Y')} | "
        f"🕒 {now.strftime('%I:%M:%S %p')} IST"
    )

    st.divider()

    # Detection Metrics
    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "📏 Obstacle Distance",
            f"{distance} cm"
        )

    with col2:
        if distance <= 20:
            st.error("🚨 DANGER - OBSTACLE VERY CLOSE")
        elif distance <= 50:
            st.warning("⚠️ WARNING - OBSTACLE DETECTED")
        else:
            st.success("✅ PATH CLEAR")

    st.divider()

    # Automatic Robot Status
    st.subheader("🤖 Automatic Robot Safety Control")

    if distance <= 20:
        st.error("🛑 AUTO STOP ACTIVATED")
        st.write("Obstacle is very close. Simulated robot movement stopped.")

    elif distance <= 50:
        st.warning("⚠️ SLOW DOWN")
        st.write("Obstacle detected nearby. Simulated robot should slow down.")

    else:
        st.success("✅ SAFE TO MOVE")
        st.write("No nearby obstacle in the simulated detection range.")

    st.divider()

    # Graph
    st.subheader("📊 Live Obstacle Distance Graph")

    if st.session_state.obstacle_history:

        df = pd.DataFrame(
            st.session_state.obstacle_history
        )

        st.line_chart(
            df,
            x="Time",
            y="Distance",
            color="#0284C7",
            height=350
        )

    else:
        st.info("Collecting obstacle detection data...")

    st.divider()

    # Controls
    st.subheader("⚙️ Detection Controls")

    c1, c2 = st.columns(2)

    with c1:
        if st.button("▶️ Start Detection", use_container_width=True):
            st.session_state.obstacle_running = True
            st.session_state.obstacle_last_record = None

    with c2:
        if st.button("⏸️ Pause Detection", use_container_width=True):
            st.session_state.obstacle_running = False

    if st.session_state.obstacle_running:
        st.success("Live obstacle simulation is running.")
    else:
        st.warning("Obstacle simulation is paused.")

    st.caption(
        "Distance updates every 3 seconds. "
        "This is a software simulation, not a physical sensor reading."
    )


obstacle_live()
