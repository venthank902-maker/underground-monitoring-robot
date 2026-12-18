import streamlit as st
import pandas as pd
from datetime import datetime
from zoneinfo import ZoneInfo
from sensors import get_sensor_data

st.set_page_config(
    page_title="Live Gas Monitoring",
    page_icon="☁️",
    layout="wide"
)

# Initialize Gas History
if "gas_history" not in st.session_state:
    st.session_state.gas_history = []

if "gas_last_record" not in st.session_state:
    st.session_state.gas_last_record = None


# BLUE AND WHITE THEME
st.markdown("""
<style>

.stApp {
    background-color: #F4F9FF;
}

.hero-header {
    background: linear-gradient(110deg, #102D4D, #087E99);
    padding: 35px 28px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 5px 18px rgba(0,60,100,0.18);
}

.hero-header h1 {
    color: white !important;
    font-size: 36px !important;
    font-weight: 800 !important;
}

.hero-header p {
    color: #F0F9FF !important;
}

[data-testid="stMetric"] {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #B9DDF5;
    box-shadow: 0 4px 12px rgba(0,80,150,0.08);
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

.gas-animation {
    font-size: 110px;
    display: inline-block;
    animation: gasMove 1.5s infinite alternate;
    filter: drop-shadow(0 0 20px #38BDF8);
}

@keyframes gasMove {
    from {
        transform: translateY(0) scale(1);
    }
    to {
        transform: translateY(-12px) scale(1.12);
    }
}

</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown("""
<div class="hero-header">
    <h1>☁️ LIVE GAS MONITORING</h1>
    <p>Underground Environmental Monitoring System</p>
    <p>Automatic Gas Detection & Safety Alerts</p>
</div>
""", unsafe_allow_html=True)


# GAS ANIMATION
st.markdown("""
<div style="text-align:center;padding:20px;">

    <div class="gas-animation">☁️</div>

    <h3 style="color:#0284C7 !important;">
        UNDERGROUND GAS MONITORING SYSTEM
    </h3>

</div>
""", unsafe_allow_html=True)


st.caption("Underground Monitoring Robot | Live Simulation")


# LIVE GAS MONITORING
@st.fragment(run_every="1s")
def gas_live():

    temperature, humidity, gas = get_sensor_data()

    now = datetime.now(ZoneInfo("Asia/Kolkata"))

    # Save Gas History Every 5 Seconds
    if (
        st.session_state.gas_last_record is None
        or (now - st.session_state.gas_last_record).total_seconds() >= 5
    ):
        st.session_state.gas_history.append({
            "Time": now.strftime("%I:%M:%S %p"),
            "Gas Level": gas
        })

        st.session_state.gas_history = (
            st.session_state.gas_history[-30:]
        )

        st.session_state.gas_last_record = now


    # LIVE DATE AND TIME
    st.markdown(
        f"### 📅 {now.strftime('%d-%m-%Y')} | 🕒 {now.strftime('%I:%M:%S %p')} IST"
    )

    st.divider()


    # GAS LEVEL AND STATUS
    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "☁️ Current Gas Level",
            f"{gas}%"
        )

    with col2:
        if gas > 70:
            st.error("🚨 HIGH GAS LEVEL")
        else:
            st.success("✅ NORMAL GAS LEVEL")


    st.divider()


    # LIVE GAS GRAPH
    st.subheader("📊 Live Gas Monitoring Graph")

    if st.session_state.gas_history:

        df = pd.DataFrame(
            st.session_state.gas_history
        )

        st.line_chart(
            df.set_index("Time"),
            y="Gas Level",
            color="#0284C7"
        )


    # GAS SAFETY ALERT
    if gas > 70:

        st.error(
            "⚠️ Warning! Gas level exceeds the configured safety threshold."
        )

    else:

        st.info(
            "Gas level is within the configured normal range."
        )


    st.caption(
        "Gas readings update every 5 seconds. "
        "This is a software simulation, not a physical sensor reading."
    )


gas_live()
