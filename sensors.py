
import streamlit as st
import random
from datetime import datetime
from zoneinfo import ZoneInfo


def get_sensor_data():

    now = datetime.now(ZoneInfo("Asia/Kolkata"))

    if "sensor_data" not in st.session_state:
        st.session_state.sensor_data = {
            "temperature": 30.0,
            "humidity": 60.0,
            "gas_level": 20.0
        }

        st.session_state.sensor_last_update = now

    elapsed = (
        now - st.session_state.sensor_last_update
    ).total_seconds()

    if elapsed >= 5:

        data = st.session_state.sensor_data

        data["temperature"] = round(
            max(15, min(55, data["temperature"] + random.uniform(-1.5, 1.5))), 1
        )

        data["humidity"] = round(
            max(20, min(95, data["humidity"] + random.uniform(-2, 2))), 1
        )

        data["gas_level"] = round(
            max(0, min(100, data["gas_level"] + random.uniform(-5, 5))), 1
        )

        st.session_state.sensor_last_update = now

    data = st.session_state.sensor_data

    return (
        data["temperature"],
        data["humidity"],
        data["gas_level"]
    )


def get_live_datetime():

    return datetime.now(
        ZoneInfo("Asia/Kolkata")
    ).strftime("%d-%m-%Y %I:%M:%S %p")


def get_sensor_status():

    temperature, humidity, gas_level = get_sensor_data()

    return {
        "Temperature": "DANGER" if temperature > 40 else "NORMAL",
        "Humidity": "DANGER" if humidity > 80 else "NORMAL",
        "Gas": "DANGER" if gas_level > 70 else "NORMAL"
    }
