
import streamlit as st
import streamlit.components.v1 as components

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
    <h1>🚨 EMERGENCY NOTIFICATION SYSTEM</h1>
    <p>Underground Monitoring Robot</p>
    <p>Emergency Alerts & Underground Safety Monitoring</p>
</div>
""", unsafe_allow_html=True)


# ---------------- RED 3D SHIELD ANIMATION ----------------

emergency_html = """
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

.emergency-container {
    width: 100%;
    height: 300px;
    background: linear-gradient(135deg, #071c35, #123c60);
    border-radius: 22px;
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    perspective: 900px;
    overflow: hidden;
    box-shadow: 0 10px 30px rgba(0,0,0,0.2);
}

/* ROTATING RING */

.emergency-ring {
    position: absolute;
    width: 220px;
    height: 220px;
    border: 3px solid rgba(255,50,50,0.6);
    border-radius: 50%;
    animation: ringRotate 5s linear infinite;
    box-shadow: 0 0 25px rgba(255,0,0,0.5);
}

/* RED SHIELD */

.shield-wrapper {
    width: 145px;
    height: 165px;
    position: relative;
    z-index: 3;
    animation: shieldFloat 3s ease-in-out infinite;
    filter: drop-shadow(0 0 15px red)
            drop-shadow(0 0 30px rgba(255,0,0,0.7));
}

.shield-svg {
    width: 100%;
    height: 100%;
}

/* RED PLUS INSIDE SHIELD */

.shield-plus {
    fill: #ff0000;
    stroke: #ff0000;
}

/* SCANNING LIGHT */

.emergency-scan {
    position: absolute;
    width: 80%;
    height: 3px;
    background: #ff3333;
    box-shadow: 0 0 20px red;
    animation: emergencyScan 3s ease-in-out infinite alternate;
}

/* SHIELD MOVEMENT */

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

/* RING MOVEMENT */

@keyframes ringRotate {

    0% {
        transform: rotate(0deg) scale(0.8);
        opacity: 0.3;
    }

    50% {
        transform: rotate(180deg) scale(1.1);
        opacity: 0.9;
    }

    100% {
        transform: rotate(360deg) scale(0.8);
        opacity: 0.3;
    }

}

/* SCANNING EFFECT */

@keyframes emergencyScan {

    from {
        transform: translateY(-110px);
        opacity: 0.3;
    }

    to {
        transform: translateY(110px);
        opacity: 1;
    }

}

</style>

</head>

<body>

<div class="emergency-container">

    <div class="emergency-ring"></div>

    <div class="emergency-scan"></div>

    <div class="shield-wrapper">

        <svg class="shield-svg"
             viewBox="0 0 120 140"
             xmlns="http://www.w3.org/2000/svg">

            <defs>

                <linearGradient id="redShield"
                    x1="0%" y1="0%"
                    x2="100%" y2="100%">

                    <stop offset="0%" stop-color="#ff7777"/>
                    <stop offset="50%" stop-color="#ff0000"/>
                    <stop offset="100%" stop-color="#990000"/>

                </linearGradient>

            </defs>

            <path
                d="M60 5 L110 25 L105 80
                   Q95 120 60 135
                   Q25 120 15 80
                   L10 25 Z"
                fill="url(#redShield)"
                stroke="#ffaaaa"
                stroke-width="4"
                stroke-linejoin="round"
            />

            <path
                class="shield-plus"
                d="M52 38 H68 V58 H88
                   V74 H68 V94 H52 V74
                   H32 V58 H52 Z"
            />

        </svg>

    </div>

</div>

</body>
</html>
"""

components.html(
    emergency_html,
    height=320,
    scrolling=False
)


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
