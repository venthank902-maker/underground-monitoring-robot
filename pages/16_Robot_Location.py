
import streamlit as st
import random
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Robot Location Tracking",
    page_icon="🧭",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: #f2f8ff;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* BLUE TITLE BANNER */

.page-banner {
    background: linear-gradient(120deg, #123451, #087f96);
    padding: 55px 30px;
    border-radius: 22px;
    color: white;
    margin: 35px 0 30px 0;
    box-shadow: 0 10px 25px rgba(0, 80, 130, 0.15);
}

.page-banner h1 {
    color: white !important;
    font-size: 32px;
    font-weight: bold;
    margin-bottom: 18px;
}

.page-banner p {
    color: white !important;
    font-size: 16px;
    margin: 12px 0;
}

</style>
""", unsafe_allow_html=True)


# ---------------- BLUE TITLE BANNER ----------------

st.markdown("""
<div class="page-banner">
    <h1>🧭 ROBOT LOCATION TRACKING SYSTEM</h1>
    <p>Underground Monitoring Robot</p>
    <p>Robot Position & Location Monitoring Dashboard</p>
</div>
""", unsafe_allow_html=True)


# ---------------- 3D ANIMATION ----------------

robot_animation = """
<!DOCTYPE html>
<html>
<head>
<style>

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    background: transparent;
    overflow: hidden;
}

.robot-container {
    height: 310px;
    width: 100%;
    background: linear-gradient(135deg, #06172e, #075477);
    border-radius: 22px;
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    overflow: hidden;
    perspective: 900px;
}

/* RADAR RINGS */

.radar-ring {
    position: absolute;
    width: 230px;
    height: 230px;
    border: 2px solid rgba(56,189,248,0.5);
    border-radius: 50%;
    animation: radarPulse 3s infinite ease-in-out;
}

.radar-ring.second {
    width: 170px;
    height: 170px;
    animation-delay: 1s;
}

.radar-ring.third {
    width: 110px;
    height: 110px;
    animation-delay: 2s;
}

/* RADAR SCAN */

.radar-scan {
    position: absolute;
    width: 220px;
    height: 220px;
    border-radius: 50%;
    background: conic-gradient(
        from 0deg,
        transparent 0deg,
        rgba(0,255,255,0.3) 50deg,
        transparent 100deg
    );
    animation: radarRotate 4s linear infinite;
}

/* ROBOT BODY */

.robot-3d {
    position: relative;
    width: 115px;
    height: 105px;
    background: linear-gradient(145deg, #38bdf8, #075985);
    border: 3px solid #7dd3fc;
    border-radius: 22px;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 65px;
    z-index: 3;
    box-shadow: 0 0 30px #0ea5e9;
    animation: robotFloat 3s infinite ease-in-out;
    transform-style: preserve-3d;
}

/* ROBOT LIGHT */

.robot-light {
    position: absolute;
    width: 12px;
    height: 12px;
    background: #22ff88;
    border-radius: 50%;
    top: 10px;
    right: 12px;
    box-shadow: 0 0 15px #22ff88;
    animation: blink 1s infinite;
}

/* LOCATION PIN */

.location-pin {
    position: absolute;
    top: 28px;
    right: 24%;
    font-size: 38px;
    z-index: 4;
    animation: pinBounce 2s infinite ease-in-out;
    filter: drop-shadow(0 0 10px #ff3333);
}

/* BOTTOM LABEL */

.robot-label {
    position: absolute;
    bottom: 22px;
    color: #7dd3fc;
    font-family: Arial, sans-serif;
    font-size: 16px;
    font-weight: bold;
    letter-spacing: 2px;
}

/* ANIMATIONS */

@keyframes robotFloat {
    0% {
        transform: rotateY(-20deg) translateY(0);
    }
    50% {
        transform: rotateY(20deg) translateY(-15px);
    }
    100% {
        transform: rotateY(-20deg) translateY(0);
    }
}

@keyframes radarPulse {
    0% {
        transform: scale(0.6);
        opacity: 0.2;
    }
    50% {
        transform: scale(1.1);
        opacity: 0.8;
    }
    100% {
        transform: scale(0.6);
        opacity: 0.2;
    }
}

@keyframes radarRotate {
    from {
        transform: rotate(0deg);
    }
    to {
        transform: rotate(360deg);
    }
}

@keyframes blink {
    0%, 100% {
        opacity: 1;
    }
    50% {
        opacity: 0.2;
    }
}

@keyframes pinBounce {
    0%, 100% {
        transform: translateY(0);
    }
    50% {
        transform: translateY(-15px);
    }
}

</style>
</head>

<body>

<div class="robot-container">

    <div class="radar-ring"></div>
    <div class="radar-ring second"></div>
    <div class="radar-ring third"></div>

    <div class="radar-scan"></div>

    <div class="location-pin">📍</div>

    <div class="robot-3d">

        🤖

        <div class="robot-light"></div>

    </div>

    <div class="robot-label">
        UNDERGROUND ROBOT TRACKING
    </div>

</div>

</body>
</html>
"""

components.html(
    robot_animation,
    height=320,
    scrolling=False
)


# ---------------- ROBOT LOCATION ----------------

st.info("Demo Simulation - Not real GPS data.")

if "robot_x" not in st.session_state:
    st.session_state.robot_x = 5

if "robot_y" not in st.session_state:
    st.session_state.robot_y = 5


# ---------------- POSITION METRICS ----------------

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "X Position",
        st.session_state.robot_x
    )

with col2:
    st.metric(
        "Y Position",
        st.session_state.robot_y
    )


# ---------------- MOVE ROBOT ----------------

if st.button("🤖 Move Robot"):

    st.session_state.robot_x = random.randint(1, 20)

    st.session_state.robot_y = random.randint(1, 20)

    st.rerun()


# ---------------- ROBOT POSITION MAP ----------------

st.subheader("Robot Position Map")

st.write(
    f"Current Robot Location: "
    f"({st.session_state.robot_x}, {st.session_state.robot_y})"
)

st.success("Robot location simulation is active.")
