import streamlit as st
from sensors import get_sensor_data

st.title("Temperature Monitoring")

temperature, humidity, gas_level = get_sensor_data()

st.metric("Temperature", str(temperature) + " °C")

if temperature > 40:
    st.error("High Temperature Alert!")
else:
    st.success("Temperature is Normal")

st.write("Underground Robot Temperature Monitoring")
