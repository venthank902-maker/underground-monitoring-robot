
import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
from zoneinfo import ZoneInfo
from sensors import get_sensor_data

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Sensor Trend Analysis",
    page_icon="📈",
    layout="wide"
)

# ---------------- CSS ----------------
st.markdown("""
<style>
.stApp {
    background: #f4f7fc;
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


# ---------------- TREND ANALYSIS ----------------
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


# ---------------- HEADER ----------------
st.title("📈 AI-Based Sensor Trend Analysis")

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


trend_dashboard()


# ---------------- CLEAR HISTORY ----------------
st.markdown("---")

if st.button("🗑️ Clear Sensor History", use_container_width=True):

    st.session_state.sensor_history = []
    st.session_state.last_history_time = None

    st.rerun()
