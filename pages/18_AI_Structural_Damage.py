
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="AI Structural Damage Detection",
    page_icon="🏗️",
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
    <h1>🏗️ AI Structural Damage Detection</h1>
    <p>Underground Monitoring Robot | Intelligent Structural Analysis</p>
</div>
""", unsafe_allow_html=True)


# ---------------- 3D STRUCTURAL ANIMATION ----------------

structure_animation = """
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

.structure-container {
    width: 100%;
    height: 330px;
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

/* RADAR RINGS */

.structure-ring {
    position: absolute;
    width: 245px;
    height: 245px;
    border: 2px solid rgba(0,220,255,0.5);
    border-radius: 50%;
    animation: ringPulse 3s ease-in-out infinite;
    box-shadow: 0 0 20px rgba(0,220,255,0.3);
}

.structure-ring.second {
    width: 185px;
    height: 185px;
    animation-delay: 1s;
}

.structure-ring.third {
    width: 125px;
    height: 125px;
    animation-delay: 2s;
}

/* ROTATING SCANNER */

.structure-scan {
    position: absolute;
    width: 245px;
    height: 245px;
    border-radius: 50%;
    background: conic-gradient(
        from 0deg,
        transparent 0deg,
        rgba(0,255,255,0.4) 50deg,
        transparent 100deg
    );
    animation: radarRotate 4s linear infinite;
}

/* 3D BUILDING */

.building-wrapper {
    position: relative;
    width: 170px;
    height: 170px;
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 3;
    animation: buildingFloat 4s ease-in-out infinite;
    transform-style: preserve-3d;
    filter: drop-shadow(0 0 18px #00cfff);
}

.building-icon {
    font-size: 125px;
    line-height: 1;
}

/* CRACK EFFECT */

.crack-line {
    position: absolute;
    width: 4px;
    height: 55px;
    background: #ff5555;
    box-shadow: 0 0 12px red;
    top: 43px;
    left: 82px;
    transform: rotate(25deg);
    animation: crackGlow 1.5s infinite alternate;
}

/* STRUCTURAL LIGHTS */

.structure-light {
    position: absolute;
    width: 11px;
    height: 11px;
    border-radius: 50%;
    background: #00ffff;
    box-shadow: 0 0 15px #00ffff;
    animation: lightBlink 1.5s infinite alternate;
}

.light-one {
    top: 20%;
    left: 20%;
}

.light-two {
    top: 20%;
    right: 20%;
    animation-delay: 0.5s;
}

.light-three {
    bottom: 25%;
    right: 25%;
    animation-delay: 1s;
}

/* ANIMATION LABEL */

.structure-label {
    position: absolute;
    bottom: 22px;
    color: #67e8f9;
    font-family: Arial, sans-serif;
    font-size: 15px;
    font-weight: bold;
    letter-spacing: 3px;
}

/* ANIMATIONS */

@keyframes buildingFloat {

    0% {
        transform: rotateY(-18deg) translateY(0);
    }

    50% {
        transform: rotateY(18deg) translateY(-15px);
    }

    100% {
        transform: rotateY(-18deg) translateY(0);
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

@keyframes crackGlow {

    from {
        opacity: 0.4;
        box-shadow: 0 0 5px red;
    }

    to {
        opacity: 1;
        box-shadow: 0 0 18px red;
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

<div class="structure-container">

    <div class="structure-ring"></div>

    <div class="structure-ring second"></div>

    <div class="structure-ring third"></div>

    <div class="structure-scan"></div>

    <div class="structure-light light-one"></div>

    <div class="structure-light light-two"></div>

    <div class="structure-light light-three"></div>

    <div class="building-wrapper">

        <div class="building-icon">🏗️</div>

        <div class="crack-line"></div>

    </div>

    <div class="structure-label">
        AI STRUCTURAL MONITORING SYSTEM
    </div>

</div>

</body>
</html>
"""

components.html(
    structure_animation,
    height=340,
    scrolling=False
)


# ---------------- DEMO INFORMATION ----------------

st.info("Demo Simulation - Not real sensor data")


# ---------------- STRUCTURAL INPUTS ----------------

st.write("Adjust the values to simulate structural conditions.")

crack = st.slider(
    "Wall Crack Level (%)",
    0, 100, 20
)

ceiling = st.slider(
    "Ceiling Damage Level (%)",
    0, 100, 15
)

leakage = st.slider(
    "Water Leakage Level (%)",
    0, 100, 10
)


# ---------------- RISK SCORE ----------------

risk_score = (crack + ceiling + leakage) / 3

st.metric(
    "Structural Risk Score",
    f"{risk_score:.1f}%"
)

st.progress(int(risk_score))


# ---------------- STRUCTURAL RISK RESULT ----------------

if risk_score >= 70:

    st.error("High Risk - Inspection Required")

elif risk_score >= 40:

    st.warning("Medium Risk - Monitor Carefully")

else:

    st.success("Low Risk - Demo Status Normal")


# ---------------- FOOTER ----------------

st.caption(
    "This is a project demonstration only, "
    "not a real structural safety assessment."
)
