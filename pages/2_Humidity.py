import streamlit as st
from sensors import get_sensor_data

st.title("Humidity Monitoring")

temperature, humidity, gas_level = get_sensor_data()

st.metric("Humidity", str(humidity) + " %")

if humidity > 80:
    st.error("High Humidity Alert!")
else:
    st.success("Humidity is Normal")

st.write("Underground Robot Humidity Monitoring")
