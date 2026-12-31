import streamlit as st
import streamlit.components.v1 as components

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Live Camera Monitoring",
    page_icon="📷",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "captured_photo" not in st.session_state:
    st.session_state.captured_photo = None

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background: #f2f8ff;
}

h1, h2, h3 {
    color: #123d70;
}

.camera-info {
    background: white;
    border-left: 5px solid #0891b2;
    padding: 20px;
    border-radius: 12px;
    color: #334155;
    margin: 15px 0 20px 0;
    box-shadow: 0 3px 12px rgba(20,50,90,0.08);
    line-height: 1.8;
}

.camera-info-title {
    font-size: 20px;
    font-weight: bold;
    color: #123d70;
    margin-bottom: 8px;
}

.stDownloadButton button {
    background: linear-gradient(90deg,#1269e8,#08a5d8);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: bold;
}

.live-time-box {
    background: white;
    padding: 22px;
    border-radius: 15px;
    text-align: center;
    border: 1px solid #dbeafe;
    box-shadow: 0 4px 15px rgba(20,50,90,0.08);
}
</style>
""", unsafe_allow_html=True)

# ---------------- PAGE TITLE ----------------
st.title("📷 Live Camera Monitoring")
st.subheader("Underground Robot Camera Dashboard")

# ---------------- 3D CAMERA ANIMATION ----------------
camera_html = """
<!DOCTYPE html>
<html>
<head>
<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    padding: 0;
    overflow: hidden;
    background: transparent;
    font-family: Arial;
}

.camera-3d-container {
    width: 100%;
    height: 300px;
    background: linear-gradient(135deg,#071c35,#075477);
    border-radius: 22px;
    display: flex;
    justify-content: center;
    align-items: center;
    perspective: 800px;
    overflow: hidden;
    position: relative;
}

.camera-3d {
    width: 145px;
    height: 110px;
    background: linear-gradient(145deg,#263f59,#071525);
    border: 3px solid #38bdf8;
    border-radius: 22px;
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    box-shadow: 0 0 30px #00bfff;
    animation: cameraRotate 5s infinite ease-in-out;
    z-index: 2;
}

.camera-lens {
    width: 62px;
    height: 62px;
    background: radial-gradient(circle,#38bdf8 5%,#075985 35%,#020617 75%);
    border: 5px solid #94a3b8;
    border-radius: 50%;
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
    animation: scanMove 3s infinite alternate;
}

.camera-label {
    position: absolute;
    bottom: 25px;
    color: #bae6fd;
    font-size: 13px;
    font-weight: bold;
    letter-spacing: 2px;
}

@keyframes cameraRotate {
    0% { transform: rotateY(-25deg) rotateX(10deg); }
    50% { transform: rotateY(25deg) rotateX(-10deg) translateY(-15px); }
    100% { transform: rotateY(-25deg) rotateX(10deg); }
}

@keyframes lensGlow {
    from { box-shadow: 0 0 10px #38bdf8; }
    to { box-shadow: 0 0 30px #00e5ff; }
}

@keyframes blink {
    0%,100% { opacity: 1; }
    50% { opacity: 0.2; }
}

@keyframes ringPulse {
    0% { transform: scale(0.7); opacity: 0.2; }
    50% { transform: scale(1.1); opacity: 0.8; }
    100% { transform: scale(0.7); opacity: 0.2; }
}

@keyframes scanMove {
    from { transform: translateY(-90px); }
    to { transform: translateY(90px); }
}
</style>
</head>

<body>
<div class="camera-3d-container">
    <div class="camera-ring"></div>
    <div class="camera-scan"></div>

    <div class="camera-3d">
        <div class="camera-lens"></div>
        <div class="camera-light"></div>
    </div>

    <div class="camera-label">ROBOT CAMERA ACTIVE</div>
</div>
</body>
</html>
"""

components.html(camera_html, height=320, scrolling=False)

# ---------------- CAMERA INFORMATION ----------------
st.markdown("""
<div class="camera-info">
    <div class="camera-info-title">
        📷 Camera Information
    </div>
    Capture photos using your phone or computer camera.<br>
    This is a software-based camera capture feature.<br>
    No physical robot camera is connected.
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ---------------- CAMERA CAPTURE ----------------
st.subheader("📸 Camera Capture")

st.write("Click the camera area below to capture a photo.")

captured_image = st.camera_input(
    "Capture Image",
    key="live_camera_capture"
)

if captured_image is not None:
    st.session_state.captured_photo = captured_image.getvalue()
    st.success("✅ Image captured successfully!")

# ---------------- DISPLAY PHOTO ----------------
if st.session_state.captured_photo is not None:

    st.subheader("🖼️ Captured Image")

    st.image(
        st.session_state.captured_photo,
        caption="Underground Robot Camera Image",
        use_container_width=True
    )

    st.download_button(
        label="⬇️ Download Captured Image",
        data=st.session_state.captured_photo,
        file_name="underground_robot_photo.jpg",
        mime="image/jpeg",
        use_container_width=True
    )

    if st.button("🗑️ Delete Captured Image"):
        st.session_state.captured_photo = None
        st.rerun()

# ---------------- CAMERA STATUS ----------------
st.markdown("---")
st.subheader("📊 Camera Status")

col1, col2, col3 = st.columns(3)

with col1:
    st.success("📷 Camera System: Ready")

with col2:
    st.info("⚙️ Mode: Manual Capture")

with col3:
    if st.session_state.captured_photo is not None:
        st.success("🟢 Photo: Captured")
    else:
        st.warning("🟡 Photo: Waiting")

# ---------------- LIVE IST TIME ----------------
st.markdown("---")
st.subheader("🕒 Live Date and Time")

clock_html = """
<!DOCTYPE html>
<html>
<head>
<style>
body {
    margin: 0;
    padding: 0;
    font-family: Arial, sans-serif;
    background: transparent;
}

.clock-container {
    background: linear-gradient(135deg, #071c35, #075477);
    padding: 25px;
    border-radius: 16px;
    text-align: center;
    color: white;
    box-shadow: 0 5px 20px rgba(0,0,0,0.15);
}

.clock-title {
    color: #bae6fd;
    font-size: 15px;
    font-weight: bold;
    margin-bottom: 12px;
    letter-spacing: 2px;
}

.clock-time {
    font-size: 38px;
    font-weight: bold;
    color: #ffffff;
    letter-spacing: 2px;
}

.clock-date {
    font-size: 17px;
    color: #bae6fd;
    margin-top: 12px;
}

.clock-zone {
    margin-top: 12px;
    color: #67e8f9;
    font-size: 13px;
    font-weight: bold;
}

@media(max-width: 500px) {
    .clock-time {
        font-size: 27px;
    }
}
</style>
</head>

<body>

<div class="clock-container">
    <div class="clock-title">🌏 INDIAN STANDARD TIME</div>
    <div class="clock-time" id="liveTime">Loading...</div>
    <div class="clock-date" id="liveDate">Loading...</div>
    <div class="clock-zone">📍 Asia/Kolkata | UTC +05:30</div>
</div>

<script>
function updateClock() {

    const now = new Date();

    const timeOptions = {
        timeZone: "Asia/Kolkata",
        hour: "2-digit",
        minute: "2-digit",
        second: "2-digit",
        hour12: true
    };

    const dateOptions = {
        timeZone: "Asia/Kolkata",
        weekday: "long",
        year: "numeric",
        month: "long",
        day: "2-digit"
    };

    document.getElementById("liveTime").textContent =
        new Intl.DateTimeFormat("en-IN", timeOptions).format(now);

    document.getElementById("liveDate").textContent =
        new Intl.DateTimeFormat("en-IN", dateOptions).format(now);
}

updateClock();
setInterval(updateClock, 1000);
</script>

</body>
</html>
"""

components.html(
    clock_html,
    height=190,
    scrolling=False
)

# ---------------- MOBILE INSTRUCTIONS ----------------
st.markdown("---")
st.subheader("📱 Camera Instructions")

st.markdown("""
1. Open the project in Chrome or Safari.
2. Allow camera permission.
3. Click the Capture Image area.
4. Take a photo using your device camera.
5. View the captured photo below.
6. Download the captured image if required.
""")

# ---------------- FOOTER ----------------
st.markdown("---")

st.caption(
    "Underground Monitoring Robot | "
    "Live Camera Monitoring | Demo Simulation"
)
