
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

/* ROTATING RING */

.emergency-ring {
    position: absolute;
    width: 220px;
    height: 220px;
    border: 3px solid rgba(255,50,50,0.5);
    border-radius: 50%;
    animation: ringRotate 5s linear infinite;
    box-shadow: 0 0 25px rgba(255,0,0,0.5);
}

/* RED SHIELD */

.shield-icon {
    width: 135px;
    height: 155px;
    z-index: 2;
    position: relative;
    animation: shieldFloat 3s ease-in-out infinite;
    filter: drop-shadow(0 0 18px #ff0000)
            drop-shadow(0 0 35px rgba(255,0,0,0.6));
}

/* SHIELD SVG */

.shield-icon svg {
    width: 100%;
    height: 100%;
    overflow: visible;
}

/* RED PLUS INSIDE SHIELD */

.shield-plus {
    fill: #ff0000;
}

/* SCANNING LINE */

.emergency-scan {
    position: absolute;
    width: 80%;
    height: 3px;
    background: #ff3333;
    box-shadow: 0 0 20px red;
    animation: emergencyScan 3s ease-in-out infinite alternate;
}

/* SHIELD 3D ANIMATION */

@keyframes shieldFloat {
    0% {
        transform: rotateY(-25deg) translateY(0) scale(1);
    }

    50% {
        transform: rotateY(25deg) translateY(-18px) scale(1.12);
    }

    100% {
        transform: rotateY(-25deg) translateY(0) scale(1);
    }
}

/* RING ANIMATION */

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

/* SCANNING ANIMATION */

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


# ---------------- RED 3D SHIELD ANIMATION ----------------

emergency_html = """
<div class="emergency-container">

    <div class="emergency-ring"></div>

    <div class="emergency-scan"></div>

    <div class="shield-icon">

        <svg viewBox="0 0 120 140"
             xmlns="http://www.w3.org/2000/svg">

            <defs>
                <linearGradient id="redShield"
                    x1="0%" y1="0%" x2="100%" y2="100%">

                    <stop offset="0%" stop-color="#ff7777"/>
                    <stop offset="50%" stop-color="#ff0000"/>
                    <stop offset="100%" stop-color="#990000"/>

                </linearGradient>
            </defs>

            <!-- RED SHIELD -->

            <path
                d="M60 5
                   L110 25
                   L105 80
                   Q95 120 60 135
                   Q25 120 15 80
                   L10 25 Z"
                fill="url(#redShield)"
                stroke="#ffaaaa"
                stroke-width="4"
                stroke-linejoin="round"
            />

            <!-- RED PLUS INSIDE SHIELD -->

            <path
                class="shield-plus"
                d="M52 38
                   H68
                   V58
                   H88
                   V74
                   H68
                   V94
                   H52
                   V74
                   H32
                   V58
                   H52 Z"
            />

        </svg>

    </div>

</div>
"""

st.markdown(emergency_html, unsafe_allow_html=True)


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

