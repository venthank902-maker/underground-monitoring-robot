import streamlit as st
import random
import datetime
import csv
import io

# Page Setup
st.set_page_config(page_title="Underground Monitoring Robot")
# Sidebar Navigation
st.sidebar.title("🤖 Robot Menu")

st.sidebar.page_link("app.py", label="Home", icon="🏠")

st.sidebar.page_link(
    "pages/1_Environmental_Monitoring.py",
    label="Environmental Monitoring"
)

st.sidebar.page_link(
    "pages/5_Robot_Control.py",
    label="Robot Control"
)

st.sidebar.page_link(
    "pages/2_Humidity.py",
    label="Humidity"
)

st.sidebar.page_link(
    "pages/3_Gas.py",
    label="Gas Monitoring"
)

st.sidebar.page_link(
    "pages/4_Alert.py",
    label="Alert History"
)
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.title("🔐 Underground Robot Login")

    username = st.text_input("Enter Username")
    password = st.text_input("Enter Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "robot123":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Invalid Username or Password")

    st.stop()

if st.button("🚪 Logout"):
    st.session_state.logged_in = False
    st.rerun()
st.title("🤖 Underground Monitoring Robot")
st.subheader("Environmental Monitoring Dashboard")

st.info("Demo Simulation - Not real sensor data")

# Generate Demo Sensor Values
temperature = random.randint(25, 40)
humidity = random.randint(40, 90)
air_quality = random.randint(20, 100)

# Environmental Dashboard
col1, col2, col3 = st.columns(3)

col1.metric("🌡️ Temperature", f"{temperature} °C")
col2.metric("💧 Humidity", f"{humidity} %")
col3.metric("🌫️ Air Quality", f"{air_quality}")

# Environment Status
st.subheader("🌍 Environment Status")

if temperature > 35:
    st.warning("High Temperature Alert!")
else:
    st.success("Temperature Normal")

if humidity > 80:
    st.warning("High Humidity Alert!")
else:
    st.success("Humidity Normal")

st.caption("Values are randomly generated for project demonstration only.")

# Robot Movement Simulation
st.subheader("🤖 Robot Movement Simulation")

if "position" not in st.session_state:
    st.session_state.position = 0

st.write("Robot Current Position:", st.session_state.position)

col1, col2 = st.columns(2)

with col1:
    if st.button("Move Robot ➡️"):
        st.session_state.position += 1

with col2:
    if st.button("Reset Robot"):
        st.session_state.position = 0

if st.session_state.position >= 5:
    st.success("Robot Reached Destination!")
else:
    st.info("Robot is Moving...")

st.progress(min(st.session_state.position / 5, 1.0))

# Obstacle Detection
st.subheader("🚧 Obstacle Detection")

if st.button("Check Obstacle"):
    obstacle = random.choice(["Detected", "Not Detected"])

    if obstacle == "Detected":
        st.warning("Obstacle Detected! Robot should stop.")
    else:
        st.success("No Obstacle Detected. Path is Clear.")

# Remote Data Transfer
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

# Display Environmental Records
st.subheader("📊 Environmental Data Records")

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

# Environmental Report Download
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
    # Environmental Analytics
st.subheader("📈 Environmental Analytics")

if st.session_state.records:

    st.write("Temperature History")

    chart_data = [
        record["Temperature"]
        for record in st.session_state.records
    ]

    st.line_chart(chart_data)

    st.write("Humidity History")

    humidity_data = [
        record["Humidity"]
        for record in st.session_state.records
    ]

    st.line_chart(humidity_data)

else:
    st.info("Send data to view analytics.")
    # Alert History
st.subheader("🚨 Alert History")

if "alerts" not in st.session_state:
    st.session_state.alerts = []

if st.button("Check Environment Alerts"):

    current_time = datetime.datetime.now().strftime("%H:%M:%S")

    if temperature > 35:
        st.session_state.alerts.append({
            "Time": current_time,
            "Alert": "High Temperature"
        })

    if humidity > 80:
        st.session_state.alerts.append({
            "Time": current_time,
            "Alert": "High Humidity"
        })

    if temperature <= 35 and humidity <= 80:
        st.session_state.alerts.append({
            "Time": current_time,
            "Alert": "Environment Normal"
        })

if st.session_state.alerts:

    for alert in reversed(st.session_state.alerts):
        st.warning(
            alert["Time"] + " - " + alert["Alert"]
        )

else:
    st.info("No alert history available.")
    # Robot Live Status Dashboard
st.subheader("🤖 Robot Live Status Dashboard")

if "battery" not in st.session_state:
    st.session_state.battery = 100

if "connection" not in st.session_state:
    st.session_state.connection = "Connected"

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Robot Status",
        "Active" if st.session_state.position < 5 else "Destination Reached"
    )

with col2:
    st.metric(
        "Battery Level",
        f"{st.session_state.battery}%"
    )

with col3:
    st.metric(
        "Connection",
        st.session_state.connection
    )

if st.button("Run Robot Simulation"):

    if st.session_state.battery > 0:
        st.session_state.battery -= 10
        st.session_state.position += 1
        st.success("Robot Simulation Running!")
    else:
        st.warning("Battery Low! Recharge Required.")

if st.button("Recharge Robot"):
    st.session_state.battery = 100
    st.success("Robot Battery Recharged!")
    # About Project
st.subheader("📖 About Our Project")

st.write("""
The Underground Monitoring Robot is a software-based
simulation project designed to demonstrate underground
environmental monitoring.

Main Features:
- Temperature Monitoring
- Humidity Monitoring
- Air Quality Monitoring
- Robot Movement Simulation
- Obstacle Detection Simulation
- Remote Data Transfer Simulation
- Environmental Alert History
- Report Download
""")

st.info("This project uses simulated data, not real sensors.")
# Our Team
st.subheader("👩‍💻 Our Project Team")

st.write("Department: Artificial Intelligence")

st.write("Project Title: Underground Monitoring Robot")

st.write("Team Members:")

st.markdown("""
1. Ajitha
2. Devadharshini
3. Indhumathi
4. Kanimozhi
5. Santhiya
""")

st.write("Project Guide: Faculty Guide")

st.success("Thank You for Visiting Our Project!")

