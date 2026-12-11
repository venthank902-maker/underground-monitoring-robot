import streamlit as st
from sensors import get_sensor_data

st.title("Alert Notification")

temperature, humidity, gas_level = get_sensor_data()

if temperature > 40:
    st.error("High Temperature Alert!")

if humidity > 80:
    st.warning("High Humidity Alert!")

if gas_level > 70:
    st.error("High Gas Level Alert!")

if temperature <= 40 and humidity <= 80 and gas_level <= 70:
    st.success("All Environmental Conditions are Normal")
