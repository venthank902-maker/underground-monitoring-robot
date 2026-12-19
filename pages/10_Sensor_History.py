
import streamlit as st
import pandas as pd
import streamlit.components.v1 as components
from datetime import datetime
from zoneinfo import ZoneInfo
from sensors import get_sensor_data

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Sensor History",
    page_icon="📊",
    layout="wide"
)

# ---------------- BLUE HEADING THEME ----------------
st.markdown("""
<style>

.stApp {
    background: #f4f7fc;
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
}

.metric-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #e1eaf5;
    box-shadow: 0 3px 12px rgba(20,50,90,0.06);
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


# ---------------- HEADER ----------------
st.markdown("""
<div class="title-banner">
    <h1>📊 Sensor History & Data Analytics</h1>
    <p>Underground Monitoring Robot | Historical Sensor Data Analysis</p>
</div>
""", unsafe_allow_html=True)


# ---------------- 3D SENSOR MONITORING ANIMATION ----------------

sensor_animation = """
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

.sensor-scene {
    height: 350px;
    width: 100%;
    background:
        radial-gradient(ellipse at center, #164d72 0%, #0b2949 48%, #06152e 100%);
    border-radius: 22px;
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    perspective: 1000px;
    overflow: hidden;
    box-shadow: 0 10px 30px rgba(0,0,0,0.2);
}

/* DIGITAL FLOOR */

.digital-floor {
    position: absolute;
    width: 150%;
    height: 180px;
    bottom: -80px;
    background-image:
        linear-gradient(rgba(0,220,255,0.22) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,220,255,0.22) 1px, transparent 1px);
    background-size: 35px 35px;
    transform: rotateX(65deg);
    animation: floorMove 5s linear infinite;
    opacity: 0.7;
}

/* CENTRAL 3D TOWER */

.tower-area {
    position: relative;
    width: 200px;
    height: 210px;
    display: flex;
    justify-content: center;
    align-items: center;
    transform-style: preserve-3d;
    animation: towerFloat 4s ease-in-out infinite;
    z-index: 3;
}

.tower {
    width: 105px;
    height: 145px;
    position: relative;
    transform-style: preserve-3d;
    transform: rotateY(-25deg) rotateX(8deg);
    animation: towerRotate 10s linear infinite;
}

/* TOWER FRONT */

.tower-front {
    position: absolute;
    width: 105px;
    height: 145px;
    background: linear-gradient(145deg, #1c78a4, #0b315c);
    border: 2px solid #35dfff;
    transform: translateZ(35px);
    border-radius: 9px;
    box-shadow: inset 0 0 25px rgba(0,255,255,0.15);
    display: flex;
    align-items: center;
    justify-content: center;
    flex-direction: column;
}

/* TOWER SIDE */

.tower-side {
    position: absolute;
    width: 70px;
    height: 145px;
    background: linear-gradient(160deg, #0b456c, #061d3a);
    border: 2px solid #1abbdc;
    transform: rotateY(90deg) translateZ(70px);
    border-radius: 5px;
}

/* TOWER TOP */

.tower-top {
    position: absolute;
    width: 105px;
    height: 70px;
    background: #2495b8;
    border: 2px solid #55eaff;
    transform: rotateX(90deg) translateZ(35px);
    border-radius: 7px;
}

/* TOWER SCREEN */

.tower-screen {
    width: 70px;
    height: 55px;
    border: 2px solid #54f3ff;
    background: #041c32;
    border-radius: 6px;
    color: #4ffff0;
    font-family: Arial, sans-serif;
    font-size: 11px;
    font-weight: bold;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-direction: column;
    box-shadow: 0 0 15px #00d9ff;
}

.screen-line {
    width: 42px;
    height: 3px;
    background: #00eaff;
    margin-top: 5px;
    animation: screenBlink 1.2s infinite alternate;
}

/* TOWER BASE */

.tower-base {
    position: absolute;
    bottom: -10px;
    width: 135px;
    height: 22px;
    background: linear-gradient(90deg, #087b9c, #22d6e7, #087b9c);
    border-radius: 50%;
    transform: rotateX(65deg);
    box-shadow: 0 0 25px #00d9ff;
}

/* ORBITING SENSOR NODES */

.sensor-node {
    position: absolute;
    width: 57px;
    height: 57px;
    border-radius: 50%;
    background: linear-gradient(145deg, #153f69, #071c36);
    border: 2px solid #42eaff;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 26px;
    box-shadow: 0 0 18px rgba(0,230,255,0.7);
    z-index: 5;
}

.node-temp {
    top: 15px;
    left: -5px;
    animation: nodeFloat 3s ease-in-out infinite;
}

.node-humidity {
    top: 15px;
    right: -5px;
    animation: nodeFloat 3s ease-in-out infinite 1s;
}

.node-gas {
    bottom: 5px;
    left: 72px;
    animation: nodeFloat 3s ease-in-out infinite 2s;
}

/* CONNECTION LINES */

.connection {
    position: absolute;
    height: 2px;
    background: linear-gradient(90deg, transparent, #00ffff, transparent);
    box-shadow: 0 0 8px #00ffff;
    transform-origin: left center;
    z-index: 2;
    animation: signalMove 1.5s linear infinite;
}

.line-one {
    width: 100px;
    top: 65px;
    left: 35px;
    transform: rotate(25deg);
}

.line-two {
    width: 100px;
    top: 65px;
    right: 35px;
    transform: rotate(155deg);
}

.line-three {
    width: 90px;
    bottom: 65px;
    left: 55px;
    transform: rotate(-55deg);
}

/* TOP SCANNING LIGHT */

.top-beam {
    position: absolute;
    top: 20px;
    width: 160px;
    height: 2px;
    background: #4fffff;
    box-shadow: 0 0 15px #00ffff;
    animation: beamScan 3s ease-in-out infinite;
    z-index: 4;
}

/* LABEL */

.sensor-label {
    position: absolute;
    bottom: 22px;
    color: #70eaff;
    font-family: Arial, sans-serif;
    font-size: 14px;
    font-weight: bold;
    letter-spacing: 3px;
    z-index: 6;
}

/* ANIMATIONS */

@keyframes towerRotate {
    0% {
        transform: rotateY(-25deg) rotateX(8deg);
    }
    50% {
        transform: rotateY(25deg) rotateX(8deg);
    }
    100% {
        transform: rotateY(335deg) rotateX(8deg);
    }
}

@keyframes towerFloat {
    0%, 100% {
        transform: translateY(5px);
    }
    50% {
        transform: translateY(-12px);
    }
}

@keyframes nodeFloat {
    0%, 100% {
        transform: translateY(0) scale(1);
    }
    50% {
        transform: translateY(-10px) scale(1.08);
    }
}

@keyframes floorMove {
    from {
        background-position: 0 0;
    }
    to {
        background-position: 0 35px;
    }
}

@keyframes screenBlink {
    from {
        opacity: 0.3;
        width: 15px;
    }
    to {
        opacity: 1;
        width: 42px;
    }
}

@keyframes signalMove {
    0% {
        opacity: 0.2;
    }
    50% {
        opacity: 1;
    }
    100% {
        opacity: 0.2;
    }
}

@keyframes beamScan {
    0%, 100% {
        transform: translateY(0);
        opacity: 0.2;
    }
    50% {
        transform: translateY(230px);
        opacity: 1;
    }
}

</style>

</head>

<body>

<div class="sensor-scene">

    <div class="digital-floor"></div>

    <div class="top-beam"></div>

    <div class="connection line-one"></div>
    <div class="connection line-two"></div>
    <div class="connection line-three"></div>

    <div class="tower-area">

        <div class="tower">

            <div class="tower-front">

                <div class="tower-screen">

                    SENSOR
                    <br>
                    MONITOR

                    <div class="screen-line"></div>
                    <div class="screen-line"></div>

                </div>

            </div>

            <div class="tower-side"></div>

            <div class="tower-top"></div>

        </div>

        <div class="tower-base"></div>

        <div class="sensor-node node-temp">🌡️</div>

        <div class="sensor-node node-humidity">💧</div>

        <div class="sensor-node node-gas">🌫️</div>

    </div>

    <div class="sensor-label">
        UNDERGROUND SENSOR DATA CENTER
    </div>

</div>

</body>
</html>
"""

components.html(
    sensor_animation,
    height=360,
    scrolling=False
)


# ---------------- SESSION STATE ----------------

if "sensor_history" not in st.session_state:
    st.session_state.sensor_history = []

if "last_history_time" not in st.session_state:
    st.session_state.last_history_time = None


# ---------------- DATA COLLECTION ----------------

def collect_sensor_data():

    temperature, humidity, gas = get_sensor_data()

    current_time = datetime.now(
        ZoneInfo("Asia/Kolkata")
    )

    last_time = st.session_state.last_history_time

    if (
        last_time is None
        or (current_time - last_time).total_seconds() >= 5
    ):

        record = {
            "Time": current_time.strftime(
                "%d-%m-%Y %I:%M:%S %p"
            ),
            "Temperature": temperature,
            "Humidity": humidity,
            "Gas": gas
        }

        st.session_state.sensor_history.append(record)

        st.session_state.last_history_time = current_time


# ---------------- INFORMATION ----------------

st.caption(
    "Historical analysis of simulated underground environmental data"
)

st.info(
    "This page records simulated sensor values every 5 seconds "
    "while this page is active."
)


# ---------------- LIVE DASHBOARD ----------------

@st.fragment(run_every="5s")
def history_dashboard():

    collect_sensor_data()

    history = st.session_state.sensor_history

    if not history:
        st.warning("Waiting for sensor data...")
        return

    df = pd.DataFrame(history)

    latest = df.iloc[-1]

    # ---------------- LATEST VALUES ----------------

    st.subheader("📡 Latest Sensor Values")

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
            <div class="metric-title">🔥 Gas Level</div>
            <div class="metric-value">
                {latest['Gas']}
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # ---------------- SUMMARY ----------------

    st.subheader("📌 Sensor Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Average Temperature",
            f"{df['Temperature'].mean():.1f} °C"
        )

    with col2:
        st.metric(
            "Average Humidity",
            f"{df['Humidity'].mean():.1f} %"
        )

    with col3:
        st.metric(
            "Average Gas Level",
            f"{df['Gas'].mean():.1f}"
        )

    st.markdown("---")

    # ---------------- HISTORY GRAPHS ----------------

    st.subheader("📈 Sensor History Graphs")

    tab1, tab2, tab3 = st.tabs([
        "🌡️ Temperature",
        "💧 Humidity",
        "🔥 Gas"
    ])

    with tab1:
        st.line_chart(
            df.set_index("Time")[["Temperature"]],
            height=250
        )

    with tab2:
        st.line_chart(
            df.set_index("Time")[["Humidity"]],
            height=250
        )

    with tab3:
        st.line_chart(
            df.set_index("Time")[["Gas"]],
            height=250
        )

    st.markdown("---")

    # ---------------- HISTORY TABLE ----------------

    st.subheader("📋 Historical Sensor Records")

    st.dataframe(
        df.iloc[::-1],
        use_container_width=True,
        hide_index=True
    )

    # ---------------- DOWNLOAD CSV ----------------

    csv_data = df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📥 Download Sensor History CSV",
        data=csv_data,
        file_name="sensor_history.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.caption(
        f"Total recorded samples: {len(df)}"
    )


# Run dashboard
history_dashboard()


# ---------------- CLEAR HISTORY ----------------

st.markdown("---")

if st.button(
    "🗑️ Clear History",
    use_container_width=True
):

    st.session_state.sensor_history = []
    st.session_state.last_history_time = None

    st.rerun()
