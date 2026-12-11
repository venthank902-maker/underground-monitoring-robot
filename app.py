import streamlit as st
import random
import datetime
import csv
import io

st.set_page_config(page_title="Underground Monitoring Robot")

st.title("🤖 Underground Monitoring Robot")
st.subheader("Environmental Monitoring Dashboard")

st.info("Demo Simulation - Not real sensor data")

temperature = random.randint(25, 40)
humidity = random.randint(40, 90)
air_quality = random.randint(20, 100)

col1, col2, col3 = st.columns(3)

col1.metric("🌡️ Temperature", f"{temperature} °C")
col2.metric("💧 Humidity", f"{humidity} %")
col3.metric("🌫️ Air Quality", f"{air_quality}")

st.subheader("Environment Status")

if temperature > 35:
    st.warning("High Temperature Alert!")
else:
    st.success("Temperature Normal")

if humidity > 80:
    st.warning("High Humidity Alert!")
else:
    st.success("Humidity Normal")

st.caption("Values are randomly generated for project demonstration only.")
st.subheader("🤖 Robot Movement Simulation")

if "position" not in st.session_state:
    st.session_state.position = 0

st.write("Robot Current Position:", st.session_state.position)

if st.button("Move Robot ➡️"):
    st.session_state.position += 1

if st.session_state.position >= 5:
    st.success("Robot Reached Destination!")
else:
    st.info("Robot is Moving...")

st.progress(min(st.session_state.position / 5, 1.0))

if st.button("Reset Robot"):
    st.session_state.position = 0
    st.subheader("🚧 Obstacle Detection")

if st.button("Check Obstacle"):
    obstacle = random.choice(["Detected", "Not Detected"])

    if obstacle == "Detected":
        st.warning("Obstacle Detected! Robot should stop.")
    else:
        st.success("No Obstacle Detected. Path is Clear.")
        import datetime

st.subheader("📡 Remote Data Transfer")

if "records" not in st.session_state:
    st.session_state.records = []

if st.button("Send Data to Dashboard"):

    record = {
       "Time": datetime.datetime.now(
    datetime.timezone(datetime.timedelta(hours=5, minutes=30))
).strftime("%H:%M:%S"),
        "Temperature": temperature,
        "Humidity": humidity,
        "Air Quality": air_quality
    }

    st.session_state.records.append(record)

    st.success("Data Transferred Successfully!")

st.write("Environmental Data Records")

if st.session_state.records:
    for record in st.session_state.records:
        col1, col2, col3, col4 = st.columns(4)

        col1.write("**Time**")
        col1.write(record["Time"])

        col2.write("**Temperature**")
        col2.write(str(record["Temperature"]) + " °C")

        col3.write("**Humidity**")
        col3.write(str(record["Humidity"]) + " %")

        col4.write("**Air Quality**")
        col4.write(str(record["Air Quality"]))
        
        st.divider()
else:
    st.info("No data available. Click Send Data to Dashboard.")
    from sensors import get_sensor_data
from alert import check_alert

print("UNDERGROUND MONITORING ROBOT")
print("--------------------------------")

temperature, humidity, gas_level = get_sensor_data()

print("Temperature:", temperature)
print("Humidity:", humidity)
print("Gas Level:", gas_level)

check_alert(temperature, humidity, gas_level)

st.subheader("📄 Environmental Report")

if st.session_state.records:

    output = io.StringIO()

    writer = csv.DictWriter(
        output,
        fieldnames=[
            "Time",
            "Temperature",
            "Humidity",
            "Air Quality"
        ]
    )

    writer.writeheader()
    writer.writerows(st.session_state.records)

    st.download_button(
        label="Download Environmental Report",
        data=output.getvalue(),
        file_name="environmental_report.csv",
        mime="text/csv"
    )

else:
    st.info("Send data first to generate a report.")
