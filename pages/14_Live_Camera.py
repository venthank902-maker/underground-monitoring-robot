
import streamlit as st
import streamlit.components.v1 as components

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Live Camera Monitoring",
    page_icon="📷",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background: #eff8ff;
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
    margin: 0 0 18px 0;
}

.page-banner p {
    color: white !important;
    font-size: 16px;
    margin: 12px 0;
}

/* CAMERA INFORMATION */
.camera-info-title {
    font-size: 25px;
    font-weight: bold;
    color: #263746;
    margin-bottom: 12px;
}

/* CAMERA ANIMATION BOX */
.camera-box {
    background: linear-gradient(135deg, #071d36, #087eaa);
    border-radius: 18px;
    padding: 35px;
    text-align: center;
    color: white;
    margin-bottom: 20px;
}

.camera-3d {
    width: 110px;
    height: 85px;
    background: linear-gradient(145deg, #dcecff, #6c9fc7);
    border-radius: 20px;
    margin: auto;
    position: relative;
    animation: cameraMove 2s infinite alternate;
    box-shadow: 0 10px 25px #001b35;
}

.camera-lens {
    width: 45px;
    height: 45px;
    background: radial-gradient(circle, #40cfff, #102d55 65%);
    border: 5px solid #263e58;
    border-radius: 50%;
    position: absolute;
    top: 20px;
    left: 32px;
}

.camera-light {
    width: 10px;
    height: 10px;
    background: #00ff88;
    border-radius: 50%;
    position: absolute;
    top: 12px;
    right: 15px;
    box-shadow: 0 0 12px #00ff88;
}

@keyframes cameraMove {
    from { transform: translateY(0px) rotate(-3deg); }
    to { transform: translateY(-12px) rotate(3deg); }
}

.camera-status {
    background: #e8fff0;
    padding: 15px;
    border-radius: 10px;
    color: #176b3a;
    font-weight: bold;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# ---------------- BLUE TITLE BANNER ----------------
st.markdown("""
<div class="page-banner">
    <h1>📷 LIVE CAMERA MONITORING SYSTEM</h1>
    <p>Underground Monitoring Robot</p>
    <p>Live Camera Capture & Monitoring</p>
</div>
""", unsafe_allow_html=True)

# ---------------- CAMERA ANIMATION ----------------
st.markdown("""
<div class="camera-box">
    <div class="camera-3d">
        <div class="camera-lens"></div>
        <div class="camera-light"></div>
    </div>
    <h3>Underground Monitoring Robot</h3>
    <p>Camera Monitoring System</p>
</div>
""", unsafe_allow_html=True)

# ---------------- CAMERA INFORMATION ----------------
st.markdown("""
<div class="camera-info-title">
    📷 Camera Information
</div>

Capture photos using your phone or computer camera.

This is a software-based camera capture feature.

No physical robot camera is connected.
""", unsafe_allow_html=True)

st.divider()

# ---------------- CAMERA CAPTURE ----------------
st.subheader("📸 Capture Image")

photo = st.camera_input(
    "Capture Image",
    key="robot_camera"
)

if photo is not None:
    st.success("Photo captured successfully!")

    st.image(
        photo,
        caption="Captured Camera Image",
        use_container_width=True
    )

    image_bytes = photo.getvalue()

    st.download_button(
        label="⬇️ Download Captured Image",
        data=image_bytes,
        file_name="robot_camera_image.png",
        mime="image/png",
        use_container_width=True
    )
else:
    st.info("Click the camera area to capture a photo.")

st.divider()

# ---------------- CAMERA STATUS ----------------
st.subheader("📊 Camera Status")

col1, col2, col3 = st.columns(3)

with col1:
    st.success("📷 Camera System: Ready")

with col2:
    st.info("⚙️ Mode: Manual Capture")

with col3:
    if photo is not None:
        st.success("🟢 Photo: Captured")
    else:
        st.warning("🟡 Photo: Waiting")

st.divider()

# ---------------- CAMERA INSTRUCTIONS ----------------
st.subheader("📱 Camera Instructions")

st.markdown("""
1. Open the project directly in Chrome or Safari.

2. Allow camera permission when your browser asks.

3. Click the Capture Image camera area.

4. Take a photo using your phone or computer camera.

5. The captured photo will appear below.

6. Click Download Captured Image to save your photo.
""")

st.divider()

# ---------------- LIVE DATE AND TIME ----------------
st.subheader("🕒 Date and Time")

components.html("""
<!DOCTYPE html>
<html>
<head>
<style>
    body {
        margin: 0;
        padding: 0;
        background: transparent;
        font-family: Arial, sans-serif;
    }

    #clock {
        font-size: 22px;
        color: #263746;
        padding: 8px 0;
        font-weight: 500;
    }
</style>
</head>

<body>
    <div id="clock">Loading...</div>

    <script>
        function updateClock() {
            const now = new Date();

            const date = new Intl.DateTimeFormat('en-GB', {
                timeZone: 'Asia/Kolkata',
                day: '2-digit',
                month: '2-digit',
                year: 'numeric'
            }).format(now);

            const time = new Intl.DateTimeFormat('en-GB', {
                timeZone: 'Asia/Kolkata',
                hour: '2-digit',
                minute: '2-digit',
                second: '2-digit',
                hour12: false
            }).format(now);

            document.getElementById("clock").textContent =
                date + " " + time;
        }

        updateClock();
        setInterval(updateClock, 1000);
    </script>
</body>
</html>
""", height=55)

st.divider()

# ---------------- FOOTER ----------------
st.markdown("""
<div style="
    text-align:center;
    color:gray;
    font-size:16px;
    padding:15px;
">
    Underground Monitoring Robot | Live Camera Monitoring | Demo Simulation
</div>
""", unsafe_allow_html=True)
