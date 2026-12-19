
import streamlit as st
import datetime

st.set_page_config(
    page_title="Live Camera Monitoring",
    page_icon="📷",
    layout="wide"
)

# ---------------- 3D CAMERA ANIMATION ----------------
st.markdown("""
<style>

.camera-3d-container {
    height: 300px;
    background: linear-gradient(135deg, #071c35, #075477);
    border-radius: 20px;
    display: flex;
    justify-content: center;
    align-items: center;
    perspective: 800px;
    overflow: hidden;
    margin: 25px 0;
    box-shadow: 0 10px 30px rgba(0,0,0,0.2);
}

.camera-3d {
    width: 130px;
    height: 100px;
    background: linear-gradient(145deg, #263f59, #071525);
    border: 3px solid #38bdf8;
    border-radius: 22px;
    position: relative;
    display: flex;
    justify-content: center;
    align-items: center;
    box-shadow: 0 0 25px #00bfff;
    animation: cameraRotate 5s infinite ease-in-out;
    transform-style: preserve-3d;
}

.camera-lens {
    width: 55px;
    height: 55px;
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
    width: 230px;
    height: 230px;
    border: 2px solid rgba(56,189,248,0.4);
    border-radius: 50%;
    animation: ringPulse 3s infinite;
}

@keyframes cameraRotate {
    0% { transform: rotateY(-25deg) rotateX(10deg) translateY(0); }
    50% { transform: rotateY(25deg) rotateX(-10deg) translateY(-15px); }
    100% { transform: rotateY(-25deg) rotateX(10deg) translateY(0); }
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
    0% { transform: scale(0.7); opacity: 0.2; }
    50% { transform: scale(1.1); opacity: 0.8; }
    100% { transform: scale(0.7); opacity: 0.2; }
}

</style>

<div class="camera-3d-container">
    <div class="camera-ring"></div>
    <div class="camera-3d">
        <div class="camera-lens"></div>
        <div class="camera-light"></div>
    </div>
</div>
""", unsafe_allow_html=True)

st.title("📷 Live Camera Monitoring")
st.subheader("Underground Robot Camera Dashboard")

st.info("Demo Simulation - No real camera connected.")

st.camera_input("Capture Image")

st.subheader("Camera Status")

col1, col2 = st.columns(2)

with col1:
    st.success("Camera System: Ready")

with col2:
    st.info("Mode: Manual Capture")

st.write("Current Date and Time:")
st.write(datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
