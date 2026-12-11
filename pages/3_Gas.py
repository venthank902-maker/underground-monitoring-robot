import streamlit as st
from sensors import get_sensor_data

st.title("Gas Level Monitoring")

temperature, humidity, gas_level = get_sensor_data()

st.metric("Gas Level", gas_level)

if gas_level > 70:
    st.error("DANGER: High Gas Level!")
else:
    st.success("Gas Level is Normal")
