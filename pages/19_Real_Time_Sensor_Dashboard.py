import streamlit as st
import random
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="Real-Time Sensor Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Real-Time Sensor Dashboard")
st.subheader("Underground Robot Sensor Monitoring")

st.info("Demo Simulation - Not real sensor data")

if "sensor_history" not in st.session_state:
    st.session_state.sensor_history = []

if st.button("🔄 Refresh Sensor Data"):
    temperature = random.randint(25, 40)
    humidity = random.randint(40, 90)
    gas = random.randint(20, 100)

    st.session_state.sensor_history.append({
        "Time": datetime.now().strftime("%H:%M:%S"),
        "Temperature": temperature,
        "Humidity": humidity,
        "Gas Level": gas
    })

if not st.session_state.sensor_history:
    temperature = random.randint(25, 40)
    humidity = random.randint(40, 90)
    gas = random.randint(20, 100)

    st.session_state.sensor_history.append({
        "Time": datetime.now().strftime("%H:%M:%S"),
        "Temperature": temperature,
        "Humidity": humidity,
        "Gas Level": gas
    })

latest = st.session_state.sensor_history[-1]

col1, col2, col3 = st.columns(3)

col1.metric("🌡️ Temperature", f"{latest['Temperature']} °C")
col2.metric("💧 Humidity", f"{latest['Humidity']} %")
col3.metric("☁️ Gas Level", f"{latest['Gas Level']}")

st.subheader("📈 Sensor History")

df = pd.DataFrame(st.session_state.sensor_history)

st.line_chart(
    df.set_index("Time")[["Temperature", "Humidity", "Gas Level"]]
)

st.subheader("📋 Sensor Readings Table")
st.dataframe(df, use_container_width=True)

st.caption("Values are randomly generated for project demonstration.")
