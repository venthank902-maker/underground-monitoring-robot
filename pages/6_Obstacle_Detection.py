import streamlit as st
import random

st.title("🚧 Obstacle Detection")
st.info("Demo Simulation - Not real robot or sensor data.")

if "obstacle_result" not in st.session_state:
    st.session_state.obstacle_result = "Not Checked"

if st.button("Check Obstacle"):
    st.session_state.obstacle_result = random.choice(
        ["Obstacle Detected", "No Obstacle Detected"]
    )

if st.session_state.obstacle_result == "Obstacle Detected":
    st.warning("⚠️ Obstacle Detected!")
elif st.session_state.obstacle_result == "No Obstacle Detected":
    st.success("✅ No Obstacle Detected!")
else:
    st.info("Click Check Obstacle to start.")
