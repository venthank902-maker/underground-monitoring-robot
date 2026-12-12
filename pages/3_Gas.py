
import streamlit as st
import pandas as pd
from datetime import datetime
from zoneinfo import ZoneInfo
from sensors import get_sensor_data

st.set_page_config(
    page_title="Live Gas Detection",
    page_icon="☁️",
    layout="wide"
)

# Initialize History
if "gas_history" not in st.session_state:
    st.session_state.gas_history = []

if "gas_last_record" not in st.session_state:
    st.session_state.gas_last_record = None


# Blue Theme
st.markdown("""
<style>
.stApp {
    background-color: #F4F9FF;
}

.hero-header {
    background: linear-gradient(
        110deg,
        #102D4D 0%,
        #087E99 100%
    );
    padding: 35px 28px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 5px 18px rgba(0, 60, 100, 0.18);
}

.hero-header h1 {
    color: white !important;
    font-size: 36px !important;
    font-weight: 800 !important;
    margin: 0 0 18px 0;
}

.hero-header p {
    color: #F0F9FF !important;
    font-size: 15px;
    margin: 12px 0;
}

[data-testid="stMetric"] {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #B9DDF5;
    box-shadow: 0 4px 12px rgba(0, 80, 150, 0.08);
}

[data-testid="stMetricLabel"] {
    color: #075985 !important;
    font-weight: bold;
}

[data-testid="stMetricValue"] {
    color: #0369A1 !important;
    font-weight: bold;
}

h2, h3 {
    color: #075985 !important;
}
</style>
""", unsafe_allow_html=True)


# Header
st.markdown("""
<div class="hero-header">
    <h1>☁️ LIVE GAS DETECTION</h1>
    <p>Underground Gas Monitoring & Safety System</p>
    <p>Automatic Gas Level Simulation & Danger Alerts</p>
</div>
""", unsafe_allow_html=True)

st.caption("Underground Monitoring Robot | Live Simulation")


# Live Monitoring
@st.fragment(run_every="1s")
def gas_live():

    temperature, humidity, gas_level = get_sensor_data()

    now = datetime.now(ZoneInfo("Asia/Kolkata"))

    # Save graph data every 5 seconds
    if (
        st.session_state.gas_last_record is None
        or (now - st.session_state.gas_last_record).total_seconds() >= 5
    ):
        st.session_state.gas_history.append({
            "Time": now.strftime("%I:%M:%S %p"),
            "Gas Level": float(gas_level)
        })

        st.session_state.gas_history = (
            st.session_state.gas_history[-30:]
        )

        st.session_state.gas_last_record = now

    # Live Date and Time
    st.markdown(
        f"### 📅 {now.strftime('%d-%m-%Y')} | "
        f"🕒 {now.strftime('%I:%M:%S %p')} IST"
    )

    st.divider()

    # Gas Level and Status
    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "☁️ Current Gas Level",
            f"{gas_level} %"
        )

    with col2:
        if gas_level > 70:
            st.error("🚨 DANGER - HIGH GAS LEVEL")
        else:
            st.success("✅ SAFE GAS LEVEL")

    st.divider()

    # Live Gas Graph
    st.subheader("📊 Live Gas Level Graph")

    valid_history = [
        item for item in st.session_state.gas_history
        if isinstance(item, dict)
        and "Time" in item
        and "Gas Level" in item
    ]

    if valid_history:

        df = pd.DataFrame(valid_history)

        st.line_chart(
            df,
            x="Time",
            y="Gas Level",
            color="#0284C7",
            height=350
        )

    else:
        st.info("Collecting live gas data... Please wait.")

    # Gas Alert
    st.divider()
    st.subheader("🚨 Gas Safety Status")

    if gas_level > 70:
        st.error(
            "⚠️ DANGER! Gas level exceeds the configured safety threshold."
        )
    else:
        st.success(
            "✅ Gas level is within the configured safe range."
        )

    st.caption(
        "Gas values update every 5 seconds. "
        "This is a software simulation, not a physical gas sensor reading."
    )


gas_live()
