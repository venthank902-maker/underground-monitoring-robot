
import streamlit as st
import streamlit.components.v1 as components

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Predictive Maintenance",
    page_icon="🔧",
    layout="wide"
)

# ---------------- BLUE HEADING THEME ----------------

st.markdown("""
<style>

.stApp {
    background: #f4f7fc;
}

.title-banner {
    background: linear-gradient(
        100deg,
        #071a36,
        #123d70,
        #087e8b
    );
    padding: 24px;
    border-radius: 14px;
    margin-bottom: 22px;
    box-shadow: 0 5px 18px rgba(10,40,80,0.15);
}

.title-banner h1 {
    color: white !important;
    margin: 0;
    font-size: 32px;
}

.title-banner p {
    color: #dcecff;
    margin: 8px 0 0 0;
    font-size: 15px;
}

.metric-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #dce8f5;
    box-shadow: 0 3px 12px rgba(20,50,90,0.06);
}

</style>
""", unsafe_allow_html=True)


# ---------------- BLUE HEADING ----------------

st.markdown("""
<div class="title-banner">
    <h1>🔧 AI Predictive Maintenance</h1>
    <p>Underground Monitoring Robot | Intelligent Maintenance Analysis</p>
</div>
""", unsafe_allow_html=True)


# ---------------- 3D MECHANICAL GEAR ANIMATION ----------------

maintenance_animation = """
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

.engine-scene {
    width: 100%;
    height: 350px;
    background:
        radial-gradient(
            ellipse at center,
            #194c72 0%,
            #0c294a 50%,
            #06152e 100%
        );
    border-radius: 20px;
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    perspective: 1000px;
    overflow: hidden;
}

/* BACKGROUND GRID */

.engine-grid {
    position: absolute;
    width: 150%;
    height: 150%;
    background-image:
        linear-gradient(rgba(0,220,255,0.09) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,220,255,0.09) 1px, transparent 1px);
    background-size: 35px 35px;
    transform: rotateX(60deg);
    animation: gridMove 6s linear infinite;
}

/* ENGINE BASE */

.engine-base {
    position: absolute;
    width: 270px;
    height: 270px;
    border: 3px solid rgba(0,225,255,0.6);
    border-radius: 50%;
    box-shadow:
        0 0 20px rgba(0,220,255,0.3),
        inset 0 0 25px rgba(0,220,255,0.15);
    transform: rotateX(65deg);
    animation: baseRotate 12s linear infinite;
}

/* OUTER RING */

.engine-ring {
    position: absolute;
    width: 230px;
    height: 230px;
    border: 3px dashed #38dfff;
    border-radius: 50%;
    transform: rotateX(65deg);
    animation: ringSpin 8s linear infinite;
}

/* GEAR SHAPE */

.gear {
    position: absolute;
    width: 105px;
    height: 105px;
    border-radius: 50%;
    border: 12px dashed #55dfff;
    background:
        radial-gradient(circle, #164b79 30%, #0b2548 65%);
    box-shadow:
        0 0 15px rgba(0,225,255,0.6),
        inset 0 0 12px rgba(0,225,255,0.3);
    display: flex;
    align-items: center;
    justify-content: center;
    transform-style: preserve-3d;
}

.gear::before {
    content: "";
    position: absolute;
    width: 42px;
    height: 42px;
    border-radius: 50%;
    border: 5px solid #9af5ff;
    background: #0c3155;
    box-shadow: 0 0 12px #00eaff;
}

.gear-one {
    top: 65px;
    left: calc(50% - 115px);
    animation: gearClockwise 7s linear infinite;
}

.gear-two {
    top: 145px;
    left: calc(50% + 15px);
    width: 85px;
    height: 85px;
    border-color: #4dffc3;
    animation: gearReverse 5s linear infinite;
}

.gear-three {
    top: 155px;
    left: calc(50% - 125px);
    width: 70px;
    height: 70px;
    border-color: #8eb5ff;
    animation: gearClockwise 4s linear infinite;
}

/* CENTRAL ENGINE */

.engine-core {
    position: absolute;
    width: 92px;
    height: 92px;
    left: calc(50% - 46px);
    top: calc(50% - 46px);
    border-radius: 24px;
    background: linear-gradient(
        145deg,
        #50eaff,
        #1473b7,
        #092d62
    );
    border: 3px solid #a3faff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 42px;
    box-shadow:
        0 0 20px #00dfff,
        inset 0 0 15px rgba(255,255,255,0.3);
    z-index: 5;
    animation: enginePulse 2s ease-in-out infinite;
}

/* SCANNER LINE */

.engine-scanner {
    position: absolute;
    width: 2px;
    height: 280px;
    background: linear-gradient(
        to bottom,
        transparent,
        #00f5ff,
        transparent
    );
    box-shadow: 0 0 15px #00eaff;
    animation: scannerMove 3s ease-in-out infinite alternate;
    z-index: 6;
    opacity: 0.65;
}

/* FLOATING PARTICLES */

.engine-particle {
    position: absolute;
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #55efff;
    box-shadow: 0 0 12px #00eaff;
    animation: particleFloat 4s ease-in-out infinite;
}

.particle-one {
    left: 18%;
    top: 25%;
}

.particle-two {
    right: 18%;
    top: 35%;
    animation-delay: 1s;
}

.particle-three {
    left: 27%;
    bottom: 22%;
    animation-delay: 2s;
}

.particle-four {
    right: 27%;
    bottom: 20%;
    animation-delay: 1.5s;
}

/* LABEL */

.engine-label {
    position: absolute;
    bottom: 22px;
    color: #7ceeff;
    font-family: Arial, sans-serif;
    font-size: 13px;
    letter-spacing: 3px;
    font-weight: bold;
    z-index: 8;
}

/* ANIMATIONS */

@keyframes gearClockwise {
    from {
        transform: rotate(0deg);
    }
    to {
        transform: rotate(360deg);
    }
}

@keyframes gearReverse {
    from {
        transform: rotate(360deg);
    }
    to {
        transform: rotate(0deg);
    }
}

@keyframes ringSpin {
    from {
        transform: rotateX(65deg) rotateZ(0deg);
    }
    to {
        transform: rotateX(65deg) rotateZ(360deg);
    }
}

@keyframes baseRotate {
    from {
        transform: rotateX(65deg) rotateZ(360deg);
    }
    to {
        transform: rotateX(65deg) rotateZ(0deg);
    }
}

@keyframes enginePulse {
    0%, 100% {
        transform: scale(1);
        box-shadow: 0 0 18px #00dfff;
    }
    50% {
        transform: scale(1.08);
        box-shadow: 0 0 35px #00dfff;
    }
}

@keyframes scannerMove {
    from {
        transform: rotate(-35deg);
    }
    to {
        transform: rotate(35deg);
    }
}

@keyframes particleFloat {
    0%, 100% {
        transform: translateY(15px);
        opacity: 0.3;
    }
    50% {
        transform: translateY(-25px);
        opacity: 1;
    }
}

@keyframes gridMove {
    from {
        background-position: 0 0;
    }
    to {
        background-position: 0 35px;
    }
}

</style>

</head>

<body>

<div class="engine-scene">

    <div class="engine-grid"></div>

    <div class="engine-base"></div>

    <div class="engine-ring"></div>

    <div class="engine-particle particle-one"></div>
    <div class="engine-particle particle-two"></div>
    <div class="engine-particle particle-three"></div>
    <div class="engine-particle particle-four"></div>

    <div class="gear gear-one"></div>
    <div class="gear gear-two"></div>
    <div class="gear gear-three"></div>

    <div class="engine-core">
        🤖
    </div>

    <div class="engine-scanner"></div>

    <div class="engine-label">
        ROBOT ENGINE MAINTENANCE SYSTEM
    </div>

</div>

</body>
</html>
"""

components.html(
    maintenance_animation,
    height=360,
    scrolling=False
)


# ---------------- INFORMATION ----------------

st.info("Demo Simulation - Not real sensor data")


# ---------------- INPUT PARAMETERS ----------------

st.subheader("⚙️ Robot Condition Parameters")

col1, col2, col3 = st.columns(3)

with col1:
    battery = st.slider(
        "🔋 Battery Level (%)",
        0, 100, 80
    )

with col2:
    motor = st.slider(
        "🌡️ Motor Temperature (°C)",
        20, 100, 45
    )

with col3:
    vibration = st.slider(
        "📳 Motor Vibration Level (%)",
        0, 100, 20
    )


# ---------------- MAINTENANCE ANALYSIS ----------------

st.markdown("---")

st.subheader("🔍 Maintenance Analysis")

risk = 0

if battery < 30:
    risk += 35

if motor > 70:
    risk += 35

if vibration > 60:
    risk += 30

st.metric(
    "Maintenance Risk Score",
    f"{risk}%"
)

st.progress(risk)

if risk >= 70:
    st.error("🚨 High Risk - Maintenance Required")

elif risk >= 35:
    st.warning("⚠️ Medium Risk - Inspection Recommended")

else:
    st.success("✅ Low Risk - Robot Condition Normal")


# ---------------- RECOMMENDED ACTIONS ----------------

st.markdown("---")

st.subheader("🛠️ Recommended Actions")

if battery < 30:
    st.write("- Check battery and charging system.")

if motor > 70:
    st.write("- Inspect motor temperature.")

if vibration > 60:
    st.write("- Inspect motor mounting and vibration.")

if risk == 0:
    st.write("- Continue routine monitoring.")


# ---------------- FOOTER ----------------

st.caption(
    "Illustrative project simulation, not a real fault prediction."
)
