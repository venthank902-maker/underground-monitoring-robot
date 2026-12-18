import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import random

st.set_page_config(
    page_title="Daily and Weekly Report",
    page_icon="📅",
    layout="wide"
)

st.title("📅 Daily & Weekly Sensor Report")
st.subheader("Underground Robot Data Analytics")

st.info("Demo Simulation - Not real sensor data")

if "report_data" not in st.session_state:
    data = []
    for i in range(7):
        data.append({
            "Date": (datetime.now() - timedelta(days=6-i)).strftime("%Y-%m-%d"),
            "Temperature": random.randint(25, 40),
            "Humidity": random.randint(40, 90),
            "Gas Level": random.randint(20, 100)
        })
    st.session_state.report_data = data

df = pd.DataFrame(st.session_state.report_data)

choice = st.selectbox(
    "Select Report",
    ["Daily Report", "Weekly Report"]
)

if choice == "Daily Report":
    report = df.tail(1)
else:
    report = df

st.subheader(choice)

col1, col2, col3 = st.columns(3)

col1.metric("Average Temperature", f"{report['Temperature'].mean():.1f} °C")
col2.metric("Average Humidity", f"{report['Humidity'].mean():.1f} %")
col3.metric("Average Gas Level", f"{report['Gas Level'].mean():.1f}")

st.subheader("Sensor Data")
st.dataframe(report, use_container_width=True)

st.subheader("Sensor Trends")
st.line_chart(
    report.set_index("Date")[["Temperature", "Humidity", "Gas Level"]]
)

csv = report.to_csv(index=False).encode("utf-8")

st.download_button(
    "📥 Download Report (CSV)",
    data=csv,
    file_name="underground_sensor_report.csv",
    mime="text/csv"
)

st.caption("Sample demonstration data only.")
