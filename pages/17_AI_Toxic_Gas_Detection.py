
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="AI Toxic Gas Detection",
    page_icon="☣️",
    layout="wide"
)

# ---------------- BLUE HEADING THEME ----------------

st.markdown("""
<style>

.stApp {
    background: #f2f8ff;
}

.title-banner {
    background: linear-gradient(
        90deg,
        #071a36,
        #123d70,
        #087e8b
    );
    padding: 22px;
    border-radius: 12px;
    margin-bottom: 25px;
}

.title-banner h1 {
    color: white !important;
    margin: 0;
    font-size: 34px;
}

.title-banner p {
    color: #dcecff;
    margin: 10px 0 0 0;
    font-size: 15px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- PAGE HEADING ----------------

st.markdown("""
<div class="title-banner">
    <h1>☣️ AI Toxic Gas Detection</h1>
    <p>Underground Monitoring Robot | Intelligent Toxic Gas Analysis</p>
</div>
""", unsafe_allow_html=True)


# ---------------- 3D TOXIC GAS ANIMATION ----------------

toxic_animation = """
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

.toxic-container {
    width: 100%;
    height: 320px;
    background: linear-gradient(
        135deg,
        #06172e,
        #103b58,
        #07546b
    );
    border-radius: 22px;
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    perspective: 1000px;
    overflow: hidden;
    box-shadow: 0 10px 30px rgba(0,0,0,0.2);
}

/* OUTER RADAR RINGS */

.toxic-ring {
    position: absolute;
    width: 240px;
    height: 240px;
    border: 2px solid rgba(0,255,200,0.5);
    border-radius: 50%;
    animation: ringPulse 3s ease-in-out infinite;
    box-shadow: 0 0 20px rgba(0,255,200,0.3);
}

.toxic-ring.second {
    width: 180px;
    height: 180px;
    animation-delay: 1s;
}

.toxic-ring.third {
    width: 120px;
    height: 120px;
    animation-delay: 2s;
}

/* RADAR SCANNING */

.toxic-scan {
    position: absolute;
    width: 240px;
    height: 240px;
    border-radius: 50%;
    background: conic-gradient(
        from 0deg,
        transparent 0deg,
        rgba(0,255,200,0.4) 50deg,
        transparent 100deg
    );
    animation: radarRotate 4s linear infinite;
}

/* 3D TOXIC SYMBOL */

.toxic-symbol {
    position: relative;
    z-index: 3;
    width: 145px;
    height: 145px;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 105px;
    line-height: 1;
    animation: toxicFloat 3s ease-in-out infinite;
    filter: drop-shadow(0 0 15px #00ffc8)
            drop-shadow(0 0 30px rgba(0,255,200,0.6));
}

/* FLOATING GAS PARTICLES */

.gas-particle {
    position: absolute;
    width: 13px;
    height: 13px;
    background: #67ffe5;
    border-radius: 50%;
    box-shadow: 0 0 15px #00ffe0;
    animation: particleFloat 3s ease-in-out infinite;
}

.particle-one {
    left: 25%;
    top: 55%;
}

.particle-two {
    left: 38%;
    top: 35%;
    animation-delay: 0.7s;
}

.particle-three {
    right: 28%;
    top: 45%;
    animation-delay: 1.2s;
}

.particle-four {
    right: 38%;
    bottom: 25%;
    animation-delay: 1.8s;
}

/* BLINKING LIGHTS */

.toxic-light {
    position: absolute;
    width: 11px;
    height: 11px;
    background: #00ffcc;
    border-radius: 50%;
    box-shadow: 0 0 15px #00ffcc;
    animation: lightBlink 1.5s infinite alternate;
}

.light-one {
    top: 25%;
    left: 20%;
}

.light-two {
    top: 25%;
    right: 20%;
    animation-delay: 0.5s;
}

.light-three {
    bottom: 25%;
    left: 30%;
    animation-delay: 1s;
}

/* ANIMATION LABEL */

.toxic-label {
    position: absolute;
    bottom: 22px;
    color: #67ffe5;
    font-family: Arial, sans-serif;
    font-size: 15px;
    font-weight: bold;
    letter-spacing: 3px;
}

/* ANIMATIONS */

@keyframes toxicFloat {

    0% {
        transform: rotateY(-20deg) translateY(0) scale(1);
    }

    50% {
        transform: rotateY(20deg) translateY(-18px) scale(1.1);
    }

    100% {
        transform: rotateY(-20deg) translateY(0) scale(1);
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

@keyframes particleFloat {

    0% {
        transform: translateY(25px) scale(0.5);
        opacity: 0;
    }

    50% {
        transform: translateY(-20px) scale(1.2);
        opacity: 1;
    }

    100% {
        transform: translateY(-55px) scale(0.5);
        opacity: 0;
    }

}

@keyframes lightBlink {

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

<div class="toxic-container">

    <div class="toxic-ring"></div>

    <div class="toxic-ring second"></div>

    <div class="toxic-ring third"></div>

    <div class="toxic-scan"></div>

    <div class="gas-particle particle-one"></div>

    <div class="gas-particle particle-two"></div>

    <div class="gas-particle particle-three"></div>

    <div class="gas-particle particle-four"></div>

    <div class="toxic-light light-one"></div>

    <div class="toxic-light light-two"></div>

    <div class="toxic-light light-three"></div>

    <div class="toxic-symbol">
        ☣️
    </div>

    <div class="toxic-label">
        AI TOXIC GAS DETECTION SYSTEM
    </div>

</div>

</body>
</html>
"""

components.html(
    toxic_animation,
    height=330,
    scrolling=False
)


# ---------------- DEMO INFORMATION ----------------

st.info(
    "Demo Simulation - Not connected to real gas sensors."
)


# ---------------- GAS SENSOR READINGS ----------------

st.markdown("### Gas Sensor Readings")

col1, col2, col3 = st.columns(3)

with col1:

    oxygen = st.slider(
        "Oxygen Level (%)",
        0, 30, 21
    )

with col2:

    carbon_monoxide = st.slider(
        "Carbon Monoxide (ppm)",
        0, 100, 5
    )

with col3:

    methane = st.slider(
        "Methane Level (%)",
        0, 100, 1
    )


# ---------------- AI SAFETY ANALYSIS ----------------

st.markdown("### AI Safety Analysis")

if (
    oxygen < 19.5
    or carbon_monoxide >= 35
    or methane >= 1
):

    st.error("🚨 HIGH RISK - Unsafe Environment")

    st.warning("Safety inspection required.")

elif oxygen < 20.5 or carbon_monoxide >= 9:

    st.warning("⚠️ WARNING - Environmental Risk")

else:

    st.success("🟢 Normal simulated readings")


# ---------------- FOOTER ----------------

st.caption(
    "Simulation only. These are illustrative thresholds, "
    "not certified safety limits. Do not use this demo "
    "to determine whether an underground area is safe."
)
