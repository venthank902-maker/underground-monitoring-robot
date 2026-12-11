import streamlit as st
import random
import datetime

st.title("🌍 Environmental Monitoring")
st.subheader("Underground Environment Dashboard")

st.info("Demo Simulation - Not real sensor data")

# Generate simulated values
temperature = random.randint(25, 40)
humidity = random.randint(40, 90)
air_quality = random.randint(20, 100)

# Display sensor values
col1, col2, col3 = st.columns(3)

col1.metric("🌡️ Temperature", f"{temperature} °C")
col2.metric("💧 Humidity", f"{humidity} %")
col3.metric("🌫️ Air Quality", air_quality)

# Environment Alerts
st.subheader("🚨 Environment Status")

if temperature > 35:
    st.warning("High Temperature Alert!")
else:
    st.success("Temperature Normal")

if humidity > 80:
    st.warning("High Humidity Alert!")
else:
    st.success("Humidity Normal")

# Data Transfer
st.subheader("📡 Remote Data Transfer")

if "records" not in st.session_state:
    st.session_state.records = []

if st.button("Send Data to Dashboard"):

    record = {
        "Time": datetime.datetime.now().strftime("%H:%M:%S"),
        "Temperature": temperature,
        "Humidity": humidity,
        "Air Quality": air_quality
    }

    st.session_state.records.append(record)

    st.success("Data Transferred Successfully!")

# Display Records
st.subheader("📊 Environmental Data Records")

for record in st.session_state.records:
    st.write(record)
