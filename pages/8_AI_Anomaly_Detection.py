
import streamlit as st
import streamlit.components.v1 as components
from anomaly_model import detect_anomaly

st.set_page_config(
    page_title="AI Anomaly Detection",
    page_icon="🔍",
    layout="wide"
)

# ---------------- HEADLINE THEME ----------------

st.markdown("""
<style>

.stApp {
    background: #f2f8ff;
}

.title-banner {
    background: linear-gradient(90deg, #071a36, #123d70, #087e8b);
    padding: 22px;
    border-radius: 12px;
    margin-bottom: 25px;
}

.title-banner h1 {
    color: white !important;
    margin: 0;
}

.title-banner p {
    color: #dcecff;
    margin: 5px 0 0 0;
}

</style>
""", unsafe_allow_html=True)


# ---------------- PAGE TITLE ----------------

st.markdown("""
<div class="title-banner">
    <h1>🔍 AI Anomaly Detection</h1>
    <p>Underground Monitoring Robot | Intelligent Data Analysis</p>
</div>
""", unsafe_allow_html=True)


# ---------------- 3D ANOMALY SCANNER ----------------

anomaly_animation = """
<!DOCTYPE html>
<html>
<head>

<style>

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    padding: 0;
    background: transparent;
    overflow: hidden;
}

.anomaly-container {
    width: 100%;
    height: 320px;
    background: linear-gradient(135deg, #06152e, #10365c, #07546b);
    border-radius: 22px;
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    perspective: 1000px;
    overflow: hidden;
    box-shadow: 0 10px 30px rgba(0,0,0,0.2);
}

/* RADAR RINGS */

.anomaly-ring {
    position: absolute;
    width: 230px;
    height: 230px;
    border: 2px solid rgba(0, 220, 255, 0.5);
    border-radius: 50%;
    animation: ringPulse 3s ease-in-out infinite;
    box-shadow: 0 0 20px rgba(0,220,255,0.3);
}

.anomaly-ring.second {
    width: 170px;
    height: 170px;
    animation-delay: 1s;
}

.anomaly-ring.third {
    width: 110px;
    height: 110px;
    animation-delay: 2s;
}

/* SCANNING RADAR */

.anomaly-scan {
    position: absolute;
    width: 230px;
    height: 230px;
    border-radius: 50%;
    background: conic-gradient(
        from 0deg,
        transparent 0deg,
        rgba(0,255,255,0.4) 50deg,
        transparent 100deg
    );
    animation: radarRotate 4s linear infinite;
}

/* 3D SCANNER */

.scanner-wrapper {
    width: 150px;
    height: 150px;
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    z-index: 3;
    animation: scannerFloat 3s ease-in-out infinite;
    transform-style: preserve-3d;
    filter: drop-shadow(0 0 20px #00d9ff);
}

.scanner-icon {
    font-size: 110px;
    line-height: 1;
}

/* DETECTION DOTS */

.detection-dot {
    width: 11px;
    height: 11px;
    position: absolute;
    border-radius: 50%;
    background: #00ffff;
    box-shadow: 0 0 15px #00ffff;
    animation: dotBlink 1.5s infinite alternate;
}

.dot-one {
    top: 15px;
    left: 5px;
}

.dot-two {
    top: 10px;
    right: 5px;
    animation-delay: 0.5s;
}

.dot-three {
    bottom: 15px;
    left: 8px;
    animation-delay: 1s;
}

.dot-four {
    bottom: 10px;
    right: 8px;
    animation-delay: 0.7s;
}

/* SCANNER LABEL */

.anomaly-label {
    position: absolute;
    bottom: 22px;
    color: #67e8f9;
    font-family: Arial, sans-serif;
    font-size: 15px;
    font-weight: bold;
    letter-spacing: 3px;
}

/* ANIMATIONS */

@keyframes scannerFloat {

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

@keyframes ringPulse {

    0% {
        transform: scale(0.7);
        opacity: 0.2;
    }

    50% {
        transform: scale(1.1);
        opacity: 0.8;
    }

    100% {
        transform: scale(0.7);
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

@keyframes dotBlink {

    from {
        opacity: 0.3;
        transform: scale(0.7);
    }

    to {
        opacity: 1;
        transform: scale(1.3);
    }

}

</style>

</head>

<body>

<div class="anomaly-container">

    <div class="anomaly-ring"></div>

    <div class="anomaly-ring second"></div>

    <div class="anomaly-ring third"></div>

    <div class="anomaly-scan"></div>

    <div class="scanner-wrapper">

        <div class="scanner-icon">🔍</div>

        <div class="detection-dot dot-one"></div>

        <div class="detection-dot dot-two"></div>

        <div class="detection-dot dot-three"></div>

        <div class="detection-dot dot-four"></div>

    </div>

    <div class="anomaly-label">
        AI ANOMALY SCANNING SYSTEM
    </div>

</div>

</body>
</html>
"""

components.html(
    anomaly_animation,
    height=330,
    scrolling=False
)


# ---------------- DEMO MODE ----------------

st.info("DEMO MODE | Simulated environmental data analysis")


# ---------------- INPUT PARAMETERS ----------------

st.subheader("🌡️ Environmental Input Parameters")

col1, col2, col3 = st.columns(3)

with col1:

    temperature = st.slider(
        "Temperature (°C)", 0, 100, 30
    )

with col2:

    humidity = st.slider(
        "Humidity (%)", 0, 100, 50
    )

with col3:

    gas = st.slider(
        "Gas Level", 0, 100, 30
    )

st.divider()


# ---------------- AI ANOMALY ANALYSIS ----------------

if st.button(
    "🔍 Analyze with AI",
    use_container_width=True
):

    st.write("AI Analysis Started...")

    result = detect_anomaly(
        temperature,
        humidity,
        gas
    )

    st.subheader("🤖 AI Analysis Result")

    if result == "Anomaly Detected":

        st.error("⚠️ ANOMALY DETECTED")

    else:

        st.success("✅ NORMAL CONDITION")

    st.write("AI Result:", result)

