
import streamlit as st
import random
import pandas as pd
import streamlit.components.v1 as components
from datetime import datetime

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Real-Time Sensor Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------------- BLUE THEME ----------------

st.markdown("""
<style>

.stApp {
    background: #f4f7fc;
}

.title-banner {
    background: linear-gradient(
        100deg,
        #06152e,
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
    box-shadow: 0 4px 12px rgba(20,50,90,0.06);
}

.metric-title {
    color: #64748b;
    font-size: 14px;
}

.metric-value {
    color: #123d70;
    font-size: 28px;
    font-weight: bold;
}

.section-heading {
    color: #123d70;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)


# ---------------- BLUE HEADING ----------------

st.markdown("""
<div class="title-banner">
    <h1>📊 Real-Time Sensor Dashboard</h1>
    <p>Underground Monitoring Robot | Live Environmental Sensor Monitoring</p>
</div>
""", unsafe_allow_html=True)


# ---------------- 3D HOLOGRAPHIC RADAR ANIMATION ----------------

radar_animation = """
<!DOCTYPE html>
<html>
<head>

<style>

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    overflow: hidden;
    background: transparent;
}

.radar-scene {
    width: 100%;
    height: 350px;
    position: relative;
    overflow: hidden;
    border-radius: 20px;
    background:
        radial-gradient(
            circle at center,
            #174b72 0%,
            #0b2949 45%,
            #06152e 100%
        );
    display: flex;
    align-items: center;
    justify-content: center;
    perspective: 900px;
}

/* BACKGROUND GRID */

.radar-grid {
    position: absolute;
    width: 140%;
    height: 140%;
    background-image:
        linear-gradient(
            rgba(0,220,255,0.10) 1px,
            transparent 1px
        ),
        linear-gradient(
            90deg,
            rgba(0,220,255,0.10) 1px,
            transparent 1px
        );
    background-size: 35px 35px;
    transform: rotateX(65deg) scale(1.3);
    animation: gridFlow 7s linear infinite;
}

/* RADAR PLATFORM */

.radar-platform {
    width: 250px;
    height: 250px;
    position: relative;
    transform-style: preserve-3d;
    transform: rotateX(58deg) rotateZ(-15deg);
    animation: platformFloat 4s ease-in-out infinite;
}

/* RADAR CIRCLES */

.radar-circle {
    position: absolute;
    border-radius: 50%;
    border: 2px solid rgba(0,225,255,0.65);
    box-shadow:
        0 0 12px rgba(0,225,255,0.35),
        inset 0 0 12px rgba(0,225,255,0.15);
}

.circle-one {
    width: 100%;
    height: 100%;
    top: 0;
    left: 0;
}

.circle-two {
    width: 75%;
    height: 75%;
    top: 12.5%;
    left: 12.5%;
    border-color: rgba(0,255,190,0.75);
}

.circle-three {
    width: 48%;
    height: 48%;
    top: 26%;
    left: 26%;
    border-color: rgba(100,170,255,0.9);
}

/* RADAR SCANNER */

.radar-scanner {
    position: absolute;
    width: 50%;
    height: 50%;
    top: 0;
    left: 50%;
    transform-origin: bottom left;
    background: linear-gradient(
        45deg,
        rgba(0,255,220,0.65),
        transparent 75%
    );
    clip-path: polygon(0 100%, 0 0, 100% 100%);
    animation: scannerSpin 4s linear infinite;
    opacity: 0.8;
}

/* CENTER HUB */

.radar-hub {
    position: absolute;
    width: 60px;
    height: 60px;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%) translateZ(20px);
    border-radius: 18px;
    background: linear-gradient(
        145deg,
        #41edff,
        #0876b7,
        #082e68
    );
    border: 2px solid #a5faff;
    box-shadow:
        0 0 18px #00eaff,
        0 0 35px rgba(0,220,255,0.5);
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 27px;
    animation: hubPulse 2s ease-in-out infinite;
}

/* SENSOR POINTS */

.sensor-point {
    position: absolute;
    width: 13px;
    height: 13px;
    border-radius: 50%;
    background: #4dfcff;
    box-shadow: 0 0 15px #00eaff;
    animation: pointPulse 1.5s infinite alternate;
}

.point-one {
    top: 17%;
    left: 20%;
}

.point-two {
    top: 65%;
    right: 13%;
    background: #4dffc3;
    box-shadow: 0 0 15px #4dffc3;
    animation-delay: 0.5s;
}

.point-three {
    bottom: 13%;
    left: 30%;
    background: #9dbdff;
    box-shadow: 0 0 15px #9dbdff;
    animation-delay: 1s;
}

/* FLOATING PARTICLES */

.particle {
    position: absolute;
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #69f5ff;
    box-shadow: 0 0 10px #00eaff;
    animation: particleFloat 4s ease-in-out infinite;
}

.p1 {
    top: 20%;
    left: 15%;
}

.p2 {
    top: 30%;
    right: 17%;
    animation-delay: 1s;
}

.p3 {
    bottom: 22%;
    left: 20%;
    animation-delay: 2s;
}

.p4 {
    bottom: 20%;
    right: 22%;
    animation-delay: 1.5s;
}

/* STATUS TEXT */

.radar-status {
    position: absolute;
    bottom: 22px;
    color: #76edff;
    font-family: Arial, sans-serif;
    font-size: 13px;
    letter-spacing: 3px;
    font-weight: bold;
}

/* ANIMATIONS */

@keyframes scannerSpin {
    from {
        transform: rotate(0deg);
    }
    to {
        transform: rotate(360deg);
    }
}

@keyframes platformFloat {
    0%, 100% {
        transform: rotateX(58deg) rotateZ(-15deg) translateY(0);
    }
    50% {
        transform: rotateX(58deg) rotateZ(-15deg) translateY(-10px);
    }
}

@keyframes hubPulse {
    0%, 100% {
        box-shadow: 0 0 15px #00eaff;
    }
    50% {
        box-shadow: 0 0 35px #00eaff;
    }
}

@keyframes pointPulse {
    from {
        transform: scale(0.7);
        opacity: 0.5;
    }
    to {
        transform: scale(1.5);
        opacity: 1;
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

@keyframes gridFlow {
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

<div class="radar-scene">

    <div class="radar-grid"></div>

    <div class="particle p1"></div>
    <div class="particle p2"></div>
    <div class="particle p3"></div>
    <div class="particle p4"></div>

    <div class="radar-platform">

        <div class="radar-circle circle-one"></div>
        <div class="radar-circle circle-two"></div>
        <div class="radar-circle circle-three"></div>

        <div class="radar-scanner"></div>

        <div class="sensor-point point-one"></div>
        <div class="sensor-point point-two"></div>
        <div class="sensor-point point-three"></div>

        <div class="radar-hub">📡</div>

    </div>

    <div class="radar-status">
        REAL-TIME SENSOR MONITORING
    </div>

</div>

</body>
</html>
"""

components.html(
    radar_animation,
    height=360,
    scrolling=False
)


# ---------------- INFORMATION ----------------

st.info("Demo Simulation - Not real sensor data.")


# ---------------- SESSION STATE ----------------

if "sensor_history" not in st.session_state:
    st.session_state.sensor_history = []


# ---------------- FIX OLD HISTORY KEY ERROR ----------------

# Old records may contain "Gas" instead of "Gas Level".
# Convert them to the current format.

clean_history = []

for record in st.session_state.sensor_history:

    clean_record = {
        "Time": record.get("Time", datetime.now().strftime("%H:%M:%S")),
        "Temperature": record.get("Temperature", 0),
        "Humidity": record.get("Humidity", 0),
        "Gas Level": record.get(
            "Gas Level",
            record.get("Gas", 0)
        )
    }

    clean_history.append(clean_record)

st.session_state.sensor_history = clean_history


# ---------------- SENSOR DATA GENERATION ----------------

def generate_sensor_data():

    temperature = round(random.uniform(25, 40), 1)
    humidity = round(random.uniform(40, 90), 1)
    gas = random.randint(20, 100)

    return temperature, humidity, gas


# ---------------- REFRESH SENSOR DATA ----------------

st.subheader("📡 Live Sensor Readings")

if st.button(
    "🔄 Refresh Sensor Data",
    use_container_width=True
):

    temperature, humidity, gas = generate_sensor_data()

    st.session_state.sensor_history.append({
        "Time": datetime.now().strftime("%H:%M:%S"),
        "Temperature": temperature,
        "Humidity": humidity,
        "Gas Level": gas
    })


# ---------------- INITIAL SENSOR DATA ----------------

if not st.session_state.sensor_history:

    temperature, humidity, gas = generate_sensor_data()

    st.session_state.sensor_history.append({
        "Time": datetime.now().strftime("%H:%M:%S"),
        "Temperature": temperature,
        "Humidity": humidity,
        "Gas Level": gas
    })


# ---------------- LATEST SENSOR DATA ----------------

latest = st.session_state.sensor_history[-1]


# ---------------- SENSOR METRICS ----------------

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">🌡️ Temperature</div>
        <div class="metric-value">
            {latest['Temperature']} °C
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">💧 Humidity</div>
        <div class="metric-value">
            {latest['Humidity']} %
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">☁️ Gas Level</div>
        <div class="metric-value">
            {latest['Gas Level']}
        </div>
    </div>
    """, unsafe_allow_html=True)


# ---------------- SENSOR STATUS ----------------

st.markdown("---")

st.subheader("⚙️ Sensor Status")

status1, status2, status3 = st.columns(3)

with status1:
    st.success("Temperature: Simulation Active")

with status2:
    st.success("Humidity: Simulation Active")

with status3:
    st.success("Gas: Simulation Active")


# ---------------- SENSOR HISTORY GRAPH ----------------

st.markdown("---")

st.subheader("📈 Sensor History")

df = pd.DataFrame(st.session_state.sensor_history)

st.line_chart(
    df.set_index("Time")[
        ["Temperature", "Humidity", "Gas Level"]
    ],
    height=300
)


# ---------------- SENSOR READINGS TABLE ----------------

st.markdown("---")

st.subheader("📋 Sensor Readings Table")

st.dataframe(
    df.iloc[::-1],
    use_container_width=True,
    hide_index=True
)


# ---------------- DOWNLOAD REPORT ----------------

csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    "📥 Download Sensor Report",
    data=csv_data,
    file_name="real_time_sensor_report.csv",
    mime="text/csv",
    use_container_width=True
)


# ---------------- CLEAR HISTORY ----------------

st.markdown("---")

if st.button(
    "🗑️ Clear Sensor History",
    use_container_width=True
):

    st.session_state.sensor_history = []
    st.rerun()


# ---------------- FOOTER ----------------

st.caption(
    "Values are randomly generated for project demonstration. "
    "No physical sensors are connected."
)
