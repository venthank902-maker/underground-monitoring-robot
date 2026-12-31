
import streamlit as st
import datetime
import textwrap

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Live Camera Monitoring",
    page_icon="📷",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown(textwrap.dedent("""
<style>

.stApp {
    background: #f2f8ff;
}

.camera-3d-container {
    height: 300px;
    background: linear-gradient(135deg, #071c35, #075477);
    border-radius: 22px;
    display: flex;
    justify-content: center;
    align-items: center;
    perspective: 800px;
    overflow: hidden;
    margin: 25px 0 30px 0;
    position: relative;
    box-shadow: 0 10px 30px rgba(0,0,0,0.2);
}

.camera-3d {
    width: 140px;
    height: 105px;
    background: linear-gradient(145deg, #263f59, #071525);
    border: 3px solid #38bdf8;
    border-radius: 22px;
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    box-shadow: 0 0 30px #00bfff;
    animation: cameraRotate 5s infinite ease-in-out;
    transform-style: preserve-3d;
    z-index: 2;
}

.camera-lens {
    width: 60px;
    height: 60px;
    background: radial-gradient(
        circle,
        #38bdf8 5%,
        #075985 35%,
        #020617 75%
    );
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

.camera-scan {
    position: absolute;
    width: 75%;
    height: 2px;
    background: #38bdf8;
    box-shadow: 0 0 15px #38bdf8;
    animation: scanMove 3s infinite alternate;
}

.camera-heading {
    color: #123d70;
    font-weight: 700;
}

.camera-info {
    background: white;
    border-left: 5px solid #0891b2;
    padding: 15px;
    border-radius: 10px;
    color: #334155;
    margin-bottom: 15px;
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
    from {
        box-shadow: 0 0 10px #38bdf8;
    }
    to {
        box-shadow: 0 0 30px #00e5ff;
    }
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
    from { transform: translateY(-90px); }
    to { transform: translateY(90px); }
}

</style>
"""), unsafe_allow_html=True)


# ---------------- PAGE TITLE ----------------

st.title("📷 Live Camera Monitoring")

st.subheader("Underground Robot Camera Dashboard")


# ---------------- 3D CAMERA ANIMATION ----------------

camera_html = """
<div class="camera-3d-container">

    <div class="camera-ring"></div>

    <div class="camera-scan"></div>

    <div class="camera-3d">

        <div class="camera-lens"></div>

        <div class="camera-light"></div>

    </div>

</div>
"""

st.markdown(
    textwrap.dedent(camera_html),
    unsafe_allow_html=True
)


# ---------------- CAMERA INFORMATION ----------------

st.markdown("""
<div class="camera-info">
    📷 <b>Camera Information</b><br>
    Use your phone or computer camera to capture an image.
    This is a software-based photo capture feature.
    No physical robot camera is connected.
</div>
""", unsafe_allow_html=True)


# ---------------- CAMERA CAPTURE ----------------

st.markdown(
    '<h2 class="camera-heading">📸 Camera Capture</h2>',
    unsafe_allow_html=True
)

st.write(
    "Click the camera button below to open your device camera."
)

captured_image = st.camera_input(
    "📷 Open Camera and Capture Photo",
    key="live_camera_capture"
)


# ---------------- CAPTURED IMAGE ----------------

if captured_image is not None:

    st.success("✅ Photo captured successfully!")

    st.subheader("🖼️ Captured Image")

    st.image(
        captured_image,
        caption="Underground Robot Camera Image",
        use_container_width=True
    )

    # Download Image

    st.download_button(
        label="⬇️ Download Captured Image",
        data=captured_image.getvalue(),
        file_name="underground_robot_photo.jpg",
        mime="image/jpeg",
        use_container_width=True
    )

else:

    st.info(
        "Camera is waiting. Allow camera permission "
        "when your browser asks."
    )


# ---------------- CAMERA STATUS ----------------

st.markdown("---")

st.subheader("📊 Camera Status")

col1, col2, col3 = st.columns(3)

with col1:
    st.success("📷 Camera System: Ready")

with col2:
    st.info("⚙️ Mode: Manual Capture")

with col3:
    if captured_image is not None:
        st.success("🟢 Photo: Captured")
    else:
        st.warning("🟡 Photo: Waiting")


# ---------------- CAMERA INSTRUCTIONS ----------------

st.markdown("---")

st.subheader("📱 Mobile Camera Instructions")

st.markdown("""
1. Open this project directly in Chrome or Safari.
2. Allow camera permission when requested.
3. Click the camera capture area.
4. Take a photo using your phone camera.
5. Captured image will appear below.
6. Use Download Captured Image to save your photo.
""")


# ---------------- DATE AND TIME ----------------

st.markdown("---")

st.subheader("🕒 Date and Time")

st.write(
    datetime.datetime.now().strftime(
        "%d-%m-%Y  %H:%M:%S"
    )
)

st.caption(
    "Underground Monitoring Robot | Camera Monitoring Module"
)
