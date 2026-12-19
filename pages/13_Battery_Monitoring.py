
import streamlit as st
import pandas as pd
import random
from datetime import datetime
from zoneinfo import ZoneInfo

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Smart Navigation",
    page_icon="🧭",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "navigation_history" not in st.session_state:
    st.session_state.navigation_history = []

if "navigation_distance" not in st.session_state:
    st.session_state.navigation_distance = 100

if "navigation_running" not in st.session_state:
    st.session_state.navigation_running = True

if "navigation_last_record" not in st.session_state:
    st.session_state.navigation_last_record = None


# ---------------- BLUE THEME ----------------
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
    box-shadow: 0 5px 18px rgba(0,60,100,0.18);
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

/* 3D ROBOT SCENE */
.robot-scene {
    height: 370px;
    width: 100%;
    background: radial-gradient(
        circle at center,
        #164E70,
        #0B2945 65%,
        #071B32
    );
    border-radius: 22px;
    position: relative;
    overflow: hidden;
    display: flex;
    align-items: center;
    justify-content: center;
    perspective: 900px;
    margin: 20px 0;
}

.tunnel-wall {
    position: absolute;
    width: 90%;
    height: 220px;
    border: 4px solid #38BDF8;
    border-radius: 50%;
    transform: rotateX(65deg);
    box-shadow: 0 0 20px #0EA5E9;
    opacity: 0.35;
}

.tunnel-floor {
    position: absolute;
    width: 85%;
    height: 100px;
    bottom: 45px;
    border-top: 3px dashed #38BDF8;
    transform: rotateX(55deg);
    opacity: 0.7;
}

.robot-3d {
    position: relative;
    z-index: 3;
    font-size: 95px;
    animation: robotMove 3s infinite ease-in-out;
    filter: drop-shadow(0 0 20px #38BDF8);
}

.navigation-ring {
    position: absolute;
    width: 180px;
    height: 180px;
    border: 2px solid rgba(56,189,248,0.6);
    border-radius: 50%;
    transform: rotateX(65deg);
    animation: ringPulse 2s infinite alternate;
}

.navigation-ring.second {
    width: 260px;
    height: 260px;
    animation-delay: 0.7s;
}

.navigation-line {
    position: absolute;
    width: 70%;
    height: 3px;
    background: linear-gradient(
        90deg,
        transparent,
        #38BDF8,
        #67E8F9,
        transparent
    );
    box-shadow: 0 0 15px #38BDF8;
    animation: pathMove 2s infinite linear;
}

.robot-label {
    position: absolute;
    bottom: 20px;
    color: #BAE6FD;
    font-size: 16px;
    font-weight: bold;
    letter-spacing: 2px;
}

@keyframes robotMove {
    0%,100% {
        transform: translateX(-35px) translateY(0) rotateY(-10deg);
    }
    50% {
        transform: translateX(35px) translateY(-12px) rotateY(10deg);
    }
}

@keyframes ringPulse {
    from {
        transform: rotateX(65deg) scale(0.8);
        opacity: 0.3;
    }
    to {
        transform: rotateX(65deg) scale(1.15);
        opacity: 1;
    }
}

@keyframes pathMove {
    from {
        transform: translateX(-40%);
    }
    to {
        transform: translateX(40%);
    }
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------
st.markdown("""
<div class="hero-header">
<h1>🧭 AI SMART NAVIGATION</h1>
<p>Underground Monitoring Robot</p>
<p>Intelligent Path Planning & Autonomous Navigation Simulation</p>
</div>
""", unsafe_allow_html=True)


# ---------------- 3D ROBOT ANIMATION ----------------
st.markdown("""
<div class="robot-scene">

<div class="tunnel-wall"></div>
<div class="tunnel-floor"></div>

<div class="navigation-ring"></div>
<div class="navigation-ring second"></div>

<div class="navigation-line"></div>

<div class="robot-3d">🤖</div>

<div class="robot-label">
AI AUTONOMOUS NAVIGATION SYSTEM
</div>

</div>
""", unsafe_allow_html=True)


st.caption("Underground Monitoring Robot | AI Navigation Simulation")


# ---------------- LIVE NAVIGATION ----------------
@st.fragment(run_every="1s")
def navigation_live():

    now = datetime.now(ZoneInfo("Asia/Kolkata"))

    if (
        st.session_state.navigation_running
        and (
            st.session_state.navigation_last_record is None
            or (now - st.session_state.navigation_last_record).total_seconds() >= 3
        )
    ):

        distance = random.randint(5, 150)

        st.session_state.navigation_distance = distance

        if distance <= 20:
            status = "OBSTACLE - STOP"
        elif distance <= 50:
            status = "ALTERNATE PATH"
        else:
            status = "PATH CLEAR"

        st.session_state.navigation_history.append({
            "Time": now.strftime("%I:%M:%S %p"),
            "Distance": distance,
            "Navigation Status": status
        })

        st.session_state.navigation_history = (
            st.session_state.navigation_history[-30:]
        )

        st.session_state.navigation_last_record = now

    distance = st.session_state.navigation_distance

    st.markdown(
        f"### 📅 {now.strftime('%d-%m-%Y')} | "
        f"🕒 {now.strftime('%I:%M:%S %p')} IST"
    )

    st.divider()

    # NAVIGATION METRICS
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("📏 Obstacle Distance", f"{distance} cm")

    with col2:
        st.metric(
            "🧭 Navigation Mode",
            "AUTONOMOUS" if st.session_state.navigation_running else "PAUSED"
        )

    with col3:
        st.metric(
            "📍 Path Status",
            "CLEAR" if distance > 50 else "CHECK"
        )

    st.divider()

    # AI NAVIGATION DECISION
    st.subheader("🧠 AI Navigation Decision")

    if distance <= 20:
        st.error("🚨 Obstacle very close - Simulated robot STOP.")

    elif distance <= 50:
        st.warning("⚠️ Obstacle detected - Alternative route recommended.")

    else:
        st.success("✅ Path clear - Simulated robot can continue.")

    st.divider()

    # NAVIGATION HISTORY
    st.subheader("📊 Navigation Monitoring Graph")

    if st.session_state.navigation_history:

        df = pd.DataFrame(st.session_state.navigation_history)

        st.line_chart(
            df.set_index("Time"),
            y="Distance",
            color="#0284C7",
            height=350
        )

        st.subheader("📋 Navigation History")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    # CONTROLS
    st.subheader("⚙️ Navigation Controls")

    c1, c2 = st.columns(2)

    with c1:
        if st.button("▶️ Start Navigation", use_container_width=True):
            st.session_state.navigation_running = True
            st.session_state.navigation_last_record = None

    with c2:
        if st.button("⏸️ Pause Navigation", use_container_width=True):
            st.session_state.navigation_running = False

    if st.session_state.navigation_running:
        st.success("AI navigation simulation is running.")
    else:
        st.warning("AI navigation simulation is paused.")

    st.caption(
        "Navigation updates every 3 seconds. "
        "This is a software simulation and does not control a physical robot. "
        "The navigation decisions use simulated distance thresholds, "
        "not a trained AI model."
    )


navigation_live()
