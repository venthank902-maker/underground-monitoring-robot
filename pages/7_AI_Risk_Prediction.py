
import streamlit as st
import streamlit.components.v1 as components
from ai_model import predict_risk

st.set_page_config(
    page_title="AI Risk Prediction",
    page_icon="🧠",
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
    <h1>🧠 AI Risk Prediction</h1>
    <p>Underground Monitoring Robot | Intelligent Risk Analysis</p>
</div>
""", unsafe_allow_html=True)


# ---------------- 3D AI BRAIN ANIMATION ----------------

ai_animation = """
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

.ai-container {
    width: 100%;
    height: 320px;
    background: linear-gradient(135deg, #06152e, #102f58, #07546b);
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

.ai-ring {
    position: absolute;
    width: 230px;
    height: 230px;
    border: 2px solid rgba(0, 220, 255, 0.5);
    border-radius: 50%;
    animation: ringPulse 3s ease-in-out infinite;
    box-shadow: 0 0 20px rgba(0,220,255,0.3);
}

.ai-ring.second {
    width: 180px;
    height: 180px;
    animation-delay: 1s;
}

.ai-ring.third {
    width: 125px;
    height: 125px;
    animation-delay: 2s;
}

/* RADAR SCANNING */

.ai-scan {
    position: absolute;
    width: 230px;
    height: 230px;
    border-radius: 50%;
    background: conic-gradient(
        from 0deg,
        transparent 0deg,
        rgba(0,255,255,0.4) 45deg,
        transparent 100deg
    );
    animation: radarRotate 4s linear infinite;
}

/* AI BRAIN */

.brain-wrapper {
    width: 150px;
    height: 150px;
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    z-index: 3;
    animation: brainFloat 3s ease-in-out infinite;
    transform-style: preserve-3d;
    filter: drop-shadow(0 0 18px #00d9ff)
            drop-shadow(0 0 30px rgba(0,200,255,0.5));
}

.brain-icon {
    font-size: 110px;
    line-height: 1;
}

/* NEURAL CONNECTION DOTS */

.neural-dot {
    width: 10px;
    height: 10px;
    position: absolute;
    border-radius: 50%;
    background: #00ffff;
    box-shadow: 0 0 15px #00ffff;
    animation: dotBlink 1.5s infinite alternate;
}

.dot-one {
    top: 20px;
    left: 5px;
}

.dot-two {
    top: 10px;
    right: 8px;
    animation-delay: 0.5s;
}

.dot-three {
    bottom: 20px;
    left: 10px;
    animation-delay: 1s;
}

.dot-four {
    bottom: 10px;
    right: 10px;
    animation-delay: 0.7s;
}

/* ANIMATION LABEL */

.ai-label {
    position: absolute;
    bottom: 22px;
    color: #67e8f9;
    font-family: Arial, sans-serif;
    font-size: 15px;
    font-weight: bold;
    letter-spacing: 3px;
}

/* ANIMATIONS */

@keyframes brainFloat {

    0% {
        transform: rotateY(-18deg) translateY(0) scale(1);
    }

    50% {
        transform: rotateY(18deg) translateY(-15px) scale(1.1);
    }

    100% {
        transform: rotateY(-18deg) translateY(0) scale(1);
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

<div class="ai-container">

    <div class="ai-ring"></div>

    <div class="ai-ring second"></div>

    <div class="ai-ring third"></div>

    <div class="ai-scan"></div>

    <div class="brain-wrapper">

        <div class="brain-icon">🧠</div>

        <div class="neural-dot dot-one"></div>

        <div class="neural-dot dot-two"></div>

        <div class="neural-dot dot-three"></div>

        <div class="neural-dot dot-four"></div>

    </div>

    <div class="ai-label">
        AI RISK ANALYSIS SYSTEM
    </div>

</div>

</body>
</html>
"""

components.html(
    ai_animation,
    height=330,
    scrolling=False
)


# ---------------- DEMO MODE ----------------

st.info("DEMO MODE | AI prediction using simulated environmental data")


# ---------------- ENVIRONMENTAL INPUT PARAMETERS ----------------

st.subheader("🌡️ Environmental Input Parameters")

col1, col2 = st.columns(2)

with col1:

    temperature = st.slider(
        "Temperature (°C)", 0, 100, 30
    )

    humidity = st.slider(
        "Humidity (%)", 0, 100, 50
    )

with col2:

    gas = st.slider(
        "Gas Level", 0, 100, 30
    )

    obstacle = st.slider(
        "Obstacle Distance (cm)", 0, 200, 100
    )

st.divider()


# ---------------- AI RISK PREDICTION ----------------

if st.button(
    "🔍 Predict Underground Risk",
    use_container_width=True
):

    risk, confidence = predict_risk(
        temperature,
        humidity,
        gas,
        obstacle
    )

    st.subheader("🤖 AI Prediction Result")

    if risk == "High":

        st.error("🚨 HIGH RISK DETECTED")

    elif risk == "Medium":

        st.warning("⚠️ MEDIUM RISK DETECTED")

    else:

        st.success("✅ LOW RISK")

    st.metric(
        "Prediction Confidence",
        f"{confidence:.2%}"
    )


# ---------------- FOOTER ----------------

st.caption(
    "Experimental demonstration using synthetic training data. "
    "Not intended for real underground safety decisions."
)
