
import streamlit as st
import pandas as pd
import numpy as np
import streamlit.components.v1 as components
from datetime import datetime
from zoneinfo import ZoneInfo
from sensors import get_sensor_data

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Sensor Trend Analysis",
    page_icon="📈",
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
    border: 1px solid #dce8f5;
    box-shadow: 0 3px 12px rgba(20,50,90,0.06);
}

.metric-title {
    color: #64748b;
    font-size: 14px;
}

.metric-value {
    color: #123d70;
    font-size: 25px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="title-banner">
    <h1>📈 AI-Based Sensor Trend Analysis</h1>
    <p>Underground Monitoring Robot | Intelligent Sensor Trend Prediction</p>
</div>
""", unsafe_allow_html=True)


# ---------------- 3D PREDICTIVE DATA ANIMATION ----------------

trend_animation = """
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

.trend-scene {
    width: 100%;
    height: 350px;
    background:
        radial-gradient(ellipse at center, #16466d 0%, #0b2949 50%, #06152e 100%);
    border-radius: 22px;
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    perspective: 1000px;
    overflow: hidden;
    box-shadow: 0 10px 30px rgba(0,0,0,0.2);
}

/* DIGITAL GRID */

.trend-grid {
    position: absolute;
    width: 150%;
    height: 180px;
    bottom: -75px;
    background-image:
        linear-gradient(rgba(0,220,255,0.2) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,220,255,0.2) 1px, transparent 1px);
    background-size: 35px 35px;
    transform: rotateX(65deg);
    animation: gridMove 5s linear infinite;
}

/* CENTRAL DATA CORE */

.core-wrapper {
    position: relative;
    width: 190px;
    height: 190px;
    display: flex;
    align-items: center;
    justify-content: center;
    transform-style: preserve-3d;
    animation: coreFloat 3s ease-in-out infinite;
    z-index: 4;
}

.data-core {
    width: 110px;
    height: 110px;
    border-radius: 25px;
    background: linear-gradient(
        145deg,
        #25d9f0,
        #1266a4,
        #092e63
    );
    border: 3px solid #75f5ff;
    display: flex;
    justify-content: center;
    align-items: center;
    color: white;
    font-size: 50px;
    box-shadow:
        0 0 20px #00dfff,
        inset 0 0 20px rgba(255,255,255,0.25);
    transform: rotateX(15deg) rotateY(20deg);
    animation: coreRotate 7s linear infinite;
}

/* INNER CORE LIGHT */

.core-light {
    position: absolute;
    width: 15px;
    height: 15px;
    border-radius: 50%;
    background: white;
    box-shadow: 0 0 20px #ffffff, 0 0 35px #00eaff;
    animation: coreBlink 1s infinite alternate;
}

/* ORBIT RINGS */

.orbit {
    position: absolute;
    width: 225px;
    height: 90px;
    border: 2px solid rgba(0, 230, 255, 0.8);
    border-radius: 50%;
    transform: rotateX(65deg);
    box-shadow: 0 0 12px rgba(0,220,255,0.4);
}

.orbit-one {
    animation: orbitRotate 5s linear infinite;
}

.orbit-two {
    width: 250px;
    height: 105px;
    border-color: rgba(0,255,190,0.8);
    transform: rotateX(65deg) rotateZ(60deg);
    animation: orbitRotateTwo 7s linear infinite;
}

.orbit-three {
    width: 275px;
    height: 120px;
    border-color: rgba(90,150,255,0.8);
    transform: rotateX(65deg) rotateZ(-60deg);
    animation: orbitRotateThree 9s linear infinite;
}

/* ORBIT DATA POINTS */

.orbit-dot {
    position: absolute;
    width: 15px;
    height: 15px;
    border-radius: 50%;
    background: #65f8ff;
    box-shadow: 0 0 15px #00eaff;
    top: 50%;
    left: 0;
}

.dot-green {
    background: #4dffc3;
    box-shadow: 0 0 15px #4dffc3;
}

.dot-blue {
    background: #80aaff;
    box-shadow: 0 0 15px #80aaff;
}

/* FLOATING DATA PARTICLES */

.data-particle {
    position: absolute;
    width: 8px;
    height: 8px;
    background: #65f8ff;
    border-radius: 50%;
    box-shadow: 0 0 12px #00eaff;
    animation: particleMove 4s ease-in-out infinite;
}

.particle-one {
    left: 20%;
    top: 30%;
}

.particle-two {
    right: 20%;
    top: 45%;
    animation-delay: 1s;
}

.particle-three {
    left: 32%;
    bottom: 25%;
    animation-delay: 2s;
}

.particle-four {
    right: 32%;
    bottom: 30%;
    animation-delay: 1.5s;
}

/* PREDICTION WAVE */

.prediction-wave {
    position: absolute;
    width: 85%;
    height: 2px;
    background: linear-gradient(
        90deg,
        transparent,
        #00eaff,
        #4dffc3,
        transparent
    );
    box-shadow: 0 0 12px #00eaff;
    animation: waveScan 3s ease-in-out infinite;
    z-index: 2;
}

/* LABEL */

.trend-label {
    position: absolute;
    bottom: 22px;
    color: #70eaff;
    font-family: Arial, sans-serif;
    font-size: 14px;
    font-weight: bold;
    letter-spacing: 3px;
    z-index: 5;
}

/* ANIMATIONS */

@keyframes coreFloat {
    0%, 100% {
        transform: translateY(0);
    }
    50% {
        transform: translateY(-12px);
    }
}

@keyframes coreRotate {
    from {
        transform: rotateX(15deg) rotateY(0deg);
    }
    to {
        transform: rotateX(15deg) rotateY(360deg);
    }
}

@keyframes orbitRotate {
    from {
        transform: rotateX(65deg) rotateZ(0deg);
    }
    to {
        transform: rotateX(65deg) rotateZ(360deg);
    }
}

@keyframes orbitRotateTwo {
    from {
        transform: rotateX(65deg) rotateZ(60deg);
    }
    to {
        transform: rotateX(65deg) rotateZ(420deg);
    }
}

@keyframes orbitRotateThree {
    from {
        transform: rotateX(65deg) rotateZ(-60deg);
    }
    to {
        transform: rotateX(65deg) rotateZ(300deg);
    }
}

@keyframes particleMove {
    0%, 100% {
        transform: translateY(15px) scale(0.6);
        opacity: 0.3;
    }
    50% {
        transform: translateY(-25px) scale(1.3);
        opacity: 1;
    }
}

@keyframes coreBlink {
    from {
        opacity: 0.4;
    }
    to {
        opacity: 1;
    }
}

@keyframes gridMove {
    from {
        background-position: 0 0;
    }
    to {
        background-position: 0 35px;
    }
}

@keyframes waveScan {
    0%, 100% {
        transform: translateY(-90px);
        opacity: 0.2;
    }
    50% {
        transform: translateY(90px);
        opacity: 1;
    }
}

</style>

</head>

<body>

<div class="trend-scene">

    <div class="trend-grid"></div>

    <div class="prediction-wave"></div>

    <div class="data-particle particle-one"></div>
    <div class="data-particle particle-two"></div>
    <div class="data-particle particle-three"></div>
    <div class="data-particle particle-four"></div>

    <div class="core-wrapper">

        <div class="orbit orbit-one">
            <div class="orbit-dot"></div>
        </div>

        <div class="orbit orbit-two">
            <div class="orbit-dot dot-green"></div>
        </div>

        <div class="orbit orbit-three">
            <div class="orbit-dot dot-blue"></div>
        </div>

        <div class="data-core">
            📈
        </div>

        <div class="core-light"></div>

    </div>

    <div class="trend-label">
        AI PREDICTIVE DATA ANALYTICS
    </div>

</div>

</body>
</html>
"""

components.html(
    trend_animation,
    height=360,
    scrolling=False
)


# ---------------- SESSION STATE ----------------

if "sensor_history" not in st.session_state:
    st.session_state.sensor_history = []

if "last_history_time" not in st.session_state:
    st.session_state.last_history_time = None


# ---------------- COLLECT SENSOR DATA ----------------

def collect_data():

    temperature, humidity, gas = get_sensor_data()

    now = datetime.now(ZoneInfo("Asia/Kolkata"))

    last_time = st.session_state.last_history_time

    if (
        last_time is None
        or (now - last_time).total_seconds() >= 5
    ):

        st.session_state.sensor_history.append({
            "Time": now.strftime("%d-%m-%Y %I:%M:%S %p"),
            "Temperature": temperature,
            "Humidity": humidity,
            "Gas": gas
        })

        st.session_state.last_history_time = now


# ---------------- INFORMATION ----------------

st.caption(
    "Intelligent analysis of simulated underground sensor data"
)

st.info(
    "This system analyses previous sensor readings and estimates "
    "future trends using linear regression."
)


# ---------------- DASHBOARD ----------------

@st.fragment(run_every="5s")
def trend_dashboard():

    collect_data()

    history = st.session_state.sensor_history

    if len(history) < 3:
        st.warning(
            "Collecting sensor data... At least 3 readings are required."
        )
        st.info(
            "Please wait for a few seconds while sensor history is collected."
        )
        return

    df = pd.DataFrame(history)

    recent = df.tail(10)

    temperature = recent["Temperature"].tolist()
    humidity = recent["Humidity"].tolist()
    gas = recent["Gas"].tolist()

    # ---------------- CURRENT VALUES ----------------

    st.subheader("📡 Current Sensor Readings")

    latest = df.iloc[-1]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">🌡️ Temperature</div>
            <div class="metric-value">{latest['Temperature']} °C</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">💧 Humidity</div>
            <div class="metric-value">{latest['Humidity']} %</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">🔥 Gas Level</div>
            <div class="metric-value">{latest['Gas']}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # ---------------- ANALYSIS ----------------

    st.subheader("🤖 AI Trend Analysis")

    temp_trend, temp_slope, temp_prediction = analyze_trend(temperature)
    humidity_trend, humidity_slope, humidity_prediction = analyze_trend(humidity)
    gas_trend, gas_slope, gas_prediction = analyze_trend(gas)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Temperature Trend",
            temp_trend
        )

    with col2:
        st.metric(
            "Humidity Trend",
            humidity_trend
        )

    with col3:
        st.metric(
            "Gas Trend",
            gas_trend
        )

    st.markdown("---")

    # ---------------- FUTURE PREDICTION ----------------

    st.subheader("🔮 Estimated Next 3 Readings")

    prediction_df = pd.DataFrame({
        "Reading": ["Next 1", "Next 2", "Next 3"],
        "Temperature": [
            round(max(15, min(55, x)), 1)
            for x in temp_prediction
        ],
        "Humidity": [
            round(max(20, min(95, x)), 1)
            for x in humidity_prediction
        ],
        "Gas": [
            round(max(0, min(100, x)), 1)
            for x in gas_prediction
        ]
    })

    st.dataframe(
        prediction_df,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Estimates are based on recent readings. "
        "They are not guaranteed future sensor values."
    )

    st.markdown("---")

    # ---------------- GRAPHS ----------------

    st.subheader("📊 Sensor Trend Graphs")

    tab1, tab2, tab3 = st.tabs([
        "🌡️ Temperature",
        "💧 Humidity",
        "🔥 Gas"
    ])

    with tab1:
        st.line_chart(
            recent.set_index("Time")[["Temperature"]],
            height=250
        )

    with tab2:
        st.line_chart(
            recent.set_index("Time")[["Humidity"]],
            height=250
        )

    with tab3:
        st.line_chart(
            recent.set_index("Time")[["Gas"]],
            height=250
        )

    st.markdown("---")

    # ---------------- RISK ANALYSIS ----------------

    st.subheader("⚠️ Environmental Risk Analysis")

    warnings = []

    if latest["Temperature"] > 40:
        warnings.append("High Temperature Detected")

    if latest["Humidity"] > 80:
        warnings.append("High Humidity Detected")

    if latest["Gas"] > 70:
        warnings.append("High Gas Level Detected")

    if temp_trend == "Increasing" and latest["Temperature"] > 35:
        warnings.append("Temperature is increasing towards the danger limit")

    if gas_trend == "Increasing" and latest["Gas"] > 50:
        warnings.append("Gas level is increasing towards the danger limit")

    if warnings:
        st.error("Potential Environmental Risk")

        for warning in warnings:
            st.warning("⚠️ " + warning)

    else:
        st.success(
            "No risk condition detected in the current simulated readings."
        )

    st.markdown("---")

    # ---------------- REPORT ----------------

    st.subheader("📋 Analysis Report")

    st.write(f"Total recorded readings: **{len(df)}**")
    st.write(f"Temperature trend: **{temp_trend}**")
    st.write(f"Humidity trend: **{humidity_trend}**")
    st.write(f"Gas trend: **{gas_trend}**")

    st.caption(
        "This is an experimental software-based trend analysis feature. "
        "It is not a validated safety prediction system."
    )


# ---------------- TREND ANALYSIS FUNCTION ----------------

def analyze_trend(values):

    values = np.array(values, dtype=float)

    if len(values) < 3:
        return "Insufficient Data", 0, []

    x = np.arange(len(values))

    slope, intercept = np.polyfit(x, values, 1)

    if slope > 0.15:
        trend = "Increasing"
    elif slope < -0.15:
        trend = "Decreasing"
    else:
        trend = "Stable"

    future_x = np.arange(
        len(values),
        len(values) + 3
    )

    predictions = slope * future_x + intercept

    return trend, slope, predictions.tolist()


trend_dashboard()


# ---------------- CLEAR HISTORY ----------------

st.markdown("---")

if st.button(
    "🗑️ Clear Sensor History",
    use_container_width=True
):

    st.session_state.sensor_history = []
    st.session_state.last_history_time = None

    st.rerun()
