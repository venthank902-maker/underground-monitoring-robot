
import streamlit as st

st.set_page_config(
    page_title="Emergency Notification",
    page_icon="🚨",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: #f2f8ff;
}

/* EMERGENCY CONTAINER */

.emergency-container {
    height: 300px;
    background: linear-gradient(135deg, #071c35, #123c60);
    border-radius: 22px;
    display: flex;
    justify-content: center;
    align-items: center;
    perspective: 900px;
    overflow: hidden;
    position: relative;
    margin: 25px 0;
    box-shadow: 0 10px 30px rgba(0,0,0,0.2);
}

/* EMERGENCY RING */

.emergency-ring {
    position: absolute;
    width: 220px;
    height: 220px;
    border: 3px solid rgba(255, 50, 50, 0.5);
    border-radius: 50%;
    animation: ringRotate 5s linear infinite;
    box-shadow: 0 0 25px rgba(255,0,0,0.5);
}

/* EMERGENCY SCAN */

.emergency-scan {
    position: absolute;
    width: 80%;
    height: 3px;
    background: #ff3333;
    box-shadow: 0 0 20px red;
    animation: emergencyScan 3s ease-in-out infinite alternate;
}

/* 3D SHIELD */

.sos-icon {
    font-size: 115px;
    z-index: 2;
    position: relative;
    animation: shieldFloat 3s ease-in-out infinite;
    filter: drop-shadow(0 0 25px red);
}

/* SHIELD CROSS */

.shield-cross {
    position: absolute;
    top: 39px;
    left: 50%;
    transform: translateX(-50%);
    font-size: 43px;
    font-weight: bold;
    color: white;
    text-shadow: 0 0 15px red;
    pointer-events: none;
}

/* ANIMATIONS */

@keyframes shieldFloat {
    0% {
        transform: rotateY(-20deg) translateY(0) scale(1);
    }

    50% {
        transform: rotateY(20deg) translateY(-15px) scale(1.1);
    }

    100% {
        transform: rotateY(-20deg) translateY(0) scale(1);
    }
}

@keyframes ringRotate {
    0% {
        transform: rotate(0deg) scale(0.8);
        opacity: 0.3;
    }

    50% {
        transform: rotate(180deg) scale(1.1);
        opacity: 0.8;
    }

    100% {
        transform: rotate(360deg) scale(0.8);
        opacity: 0.3;
    }
}

@keyframes emergencyScan {
    from {
        transform: translateY(-100px);
        opacity: 0.3;
    }

    to {
        transform: translateY(100px);
        opacity: 1;
    }
}

</style>
""", unsafe_allow_html=True)


# ---------------- PAGE TITLE ----------------

st.title("🚨 Emergency Notification System")

st.subheader("Underground Safety Alerts")


# ---------------- CORRECTED 3D SHIELD HTML ----------------

st.markdown("""
<div class="emergency-container">

    <div class="emergency-ring"></div>

    <div class="emergency-scan"></div>

    <div class="sos-icon">
        🛡️
        <div class="shield-cross">+</div>
    </div>

</div>
""", unsafe_allow_html=True)


# ---------------- EMERGENCY INFORMATION ----------------

st.info("Demo Simulation - Not connected to real sensors.")

# ---------------- GAS LEVEL ----------------

gas_level = st.slider(
    "Simulated Gas Level (%)",
    0, 100, 30
)

# ---------------- TEMPERATURE ----------------

temperature = st.slider(
    "Simulated Temperature (°C)",
    0, 60, 30
)

# ---------------- EMERGENCY ALERT ----------------

if gas_level >= 70 or temperature >= 40:

    st.error("🚨 EMERGENCY ALERT!")

    st.warning("Unsafe environmental conditions detected.")

else:

    st.success("🟢 Environment Status: Normal")


# ---------------- NOTIFICATION SETTINGS ----------------

st.subheader("Notification Settings")

notifications = st.checkbox(
    "Enable Dashboard Notifications",
    value=True
)

if notifications:

    st.info("Dashboard notifications are enabled.")

else:

    st.warning("Dashboard notifications are disabled.")

