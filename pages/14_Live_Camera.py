
import streamlit as st
import datetime

st.set_page_config(
    page_title="Live Camera Monitoring",
    page_icon="📷",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

.stApp {
    background: #f2f8ff;
}

/* 3D CAMERA ANIMATION */

.camera-3d-container {
    height: 280px;
    background: linear-gradient(135deg, #071c35, #075477);
    border-radius: 20px;
    display: flex;
    justify-content: center;
    align-items: center;
    perspective: 800px;
    overflow: hidden;
    margin: 20px 0 30px 0;
    box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    position: relative;
}

.camera-3d {
    width: 135px;
    height: 105px;
    background: linear-gradient(145deg, #263f59, #071525);
    border: 3px solid #38bdf8;
    border-radius: 22px;
    position: relative;
    display: flex;
    justify-content: center;
    align-items: center;
    box-shadow: 0 0 30px #00bfff;
    animation: cameraRotate 5s infinite ease-in-out;
    transform-style: preserve-3d;
    z-index: 2;
}

.camera-lens {
    width: 58px;
    height: 58px;
    background: radial-gradient(circle, #38bdf8 5%, #075985 35%, #020617 75%);
    border: 5px solid #94a3b8;
    border-radius: 50%;
    box-shadow: 0 0 20px #38bdf8;
    animation: lensGlow 2s infinite alternate;
}

.camera-light {
    position: absolute;
    top: 12px;
    right: 15px;
    width: 10px;
    height: 10px;
    background: #22c55e;
    border-radius: 50%;
    box-shadow: 0 0 15px #22c55e;
    animation: blink 1s infinite;
}

.camera-ring {
    position: absolute;
    width: 220px;
    height: 220px;
    border: 2px solid rgba(56,189,248,0.4);
    border-radius: 50%;
    animation: ringPulse 3s infinite;
}

.camera-scan {
    position: absolute;
    width: 75%;
    height: 2px;
    background: #38bdf8;
    box-shadow: 0 0 15px #38bdf8;
    animation: scanMove 3s infinite alternate;
}

@keyframes cameraRotate {
    0% {
        transform: rotateY(-25deg) rotateX(10deg) translateY(0);
    }
    50% {
        transform: rotateY(25deg) rotateX(-10deg) translateY(-15px);
    }
    100% {
        transform: rotateY(-25deg) rotateX(10deg) translateY(0);
    }
}

@keyframes lensGlow {
    from { box-shadow: 0 0 10px #38bdf8; }
    to { box-shadow: 0 0 30px #00e5ff; }
}

@keyframes blink {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.2; }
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

@keyframes scanMove {
    from { transform: translateY(-80px); }
    to { transform: translateY(80px); }
}

</style>
""", unsafe_allow_html=True)


# ---------------- PAGE TITLE ----------------

st.title("📷 Live Camera Monitoring")

st.subheader("Underground Robot Camera Dashboard")


# ---------------- 3D ANIMATION BELOW TITLE ----------------

st.markdown("""
<div class="camera-3d-container">

    <div class="camera-ring"></div>

    <div class="camera-scan"></div>

    <div class="camera-3d">

        <div class="camera-lens"></div>

        <div class="camera-light"></div>

    </div>

</div>
""", unsafe_allow_html=True)


# ---------------- CAMERA INFORMATION ----------------

st.info("Demo Simulation - No real robot camera connected.")

# ---------------- CAMERA CAPTURE ----------------

st.subheader("📸 Camera Capture")

captured_image = st.camera_input(
    "Capture Image",
    key="live_camera_capture"
)

# Display captured photo
if captured_image is not None:

    st.success("✅ Image captured successfully!")

    st.image(
        captured_image,
        caption="Captured Camera Image",
        use_container_width=True
    )


# ---------------- CAMERA STATUS ----------------

st.subheader("Camera Status")

col1, col2 = st.columns(2)

with col1:
    st.success("Camera System: Ready")

with col2:
    st.info("Mode: Manual Capture")


# ---------------- DATE AND TIME ----------------

st.write("Current Date and Time:")

st.write(
    datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
)
s
