
import streamlit as st
import pandas as pd
from datetime import datetime
from zoneinfo import ZoneInfo
from sensors import get_sensor_data

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Sensor History",
    page_icon="📊",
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


# ---------------- SESSION STATE ----------------
if "sensor_history" not in st.session_state:
    st.session_state.sensor_history = []

if "last_history_time" not in st.session_state:
    st.session_state.last_history_time = None


# ---------------- DATA COLLECTION ----------------
def collect_sensor_data():

    # sensors.py returns a tuple:
    # temperature, humidity, gas_level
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


# ---------------- HEADER ----------------
st.title("📊 Sensor History & Data Analytics")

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
