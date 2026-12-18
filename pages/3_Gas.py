
import streamlit as st
import pandas as pd
from datetime import datetime
from zoneinfo import ZoneInfo
from sensors import get_sensor_data

# PAGE CONFIG
st.set_page_config(
    page_title="Live Gas Monitoring",
    page_icon="🔥",
    layout="wide"
)

# SESSION STATE
if "gas_history" not in st.session_state:
    st.session_state.gas_history = []

if "gas_last_record" not in st.session_state:
    st.session_state.gas_last_record = None


# BLUE THEME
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

/* GAS ANIMATION */
.gas-animation {
    font-size: 110px;
    display: inline-block;
    animation: gasMove 0.8s infinite alternate;
    filter: drop-shadow(0 0 15px orange)
            drop-shadow(0 0 30px red);
}

@keyframes gasMove {
    0% {
        transform: scale(1) rotate(-4deg);
    }
    100% {
        transform: scale(1.15) rotate(4deg);
    }
}
</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown("""
<div class="hero-header">
    <h1>🔥 LIVE GAS MONITORING</h1>
    <p>Underground Environmental Monitoring System</p>
    <p>Automatic Gas Simulation & Safety Alerts</p>
</div>
""", unsafe_allow_html=True)


# GAS ANIMATION
st.markdown("""
<div style="text-align:center; padding:20px;">
    <div class="gas-animation">🔥</div>
    <h3 style="color:#075985 !important;">
        GAS LEVEL MONITORING SYSTEM
    </h3>
</div>
""", unsafe_allow_html=True)

st.caption("Underground Monitoring Robot | Live Simulation")


# LIVE GAS MONITORING
@st.fragment(run_every="1s")
def gas_live():

    temperature, humidity, gas = get_sensor_data()

    now = datetime.now(ZoneInfo("Asia/Kolkata"))

    # SAVE HISTORY EVERY 5 SECONDS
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

    # DATE AND TIME
    st.markdown(
        f"### 📅 {now.strftime('%d-%m-%Y')} | 🕒 {now.strftime('%I:%M:%S %p')} IST"
    )

    st.divider()

    # GAS VALUE AND STATUS
    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "🔥 Current Gas Level",
            f"{gas}%"
        )

    with col2:
        if gas > 70:
            st.error("🚨 HIGH GAS LEVEL")
        else:
            st.success("✅ NORMAL GAS LEVEL")

    st.divider()

    # GRAPH
    st.subheader("📊 Live Gas Level Graph")

    if st.session_state.gas_history:

        df = pd.DataFrame(
            st.session_state.gas_history
        )

        st.line_chart(
            df.set_index("Time"),
            y="Gas Level",
            color="#0284C7"
        )

    # ALERT INFORMATION
    if gas > 70:
        st.error(
            "⚠️ Warning! Gas level exceeds the safe threshold."
        )
    else:
        st.info(
            "Gas level is within the normal range."
        )

    st.caption(
        "Gas level updates every 5 seconds. "
        "This is a software simulation, not an actual gas sensor reading."
    )


gas_live()
