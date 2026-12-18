
import streamlit as st
import random

st.set_page_config(
    page_title="Robot Location Tracking",
    page_icon="🧭",
    layout="wide"
)

st.title("🧭 Robot Location Tracking")
st.subheader("Underground Robot Position Dashboard")

st.info("Demo Simulation - Not real GPS data.")

if "robot_x" not in st.session_state:
    st.session_state.robot_x = 5

if "robot_y" not in st.session_state:
    st.session_state.robot_y = 5

col1, col2 = st.columns(2)

with col1:
    st.metric("X Position", st.session_state.robot_x)

with col2:
    st.metric("Y Position", st.session_state.robot_y)

if st.button("🤖 Move Robot"):
    st.session_state.robot_x = random.randint(1, 20)
    st.session_state.robot_y = random.randint(1, 20)
    st.rerun()

st.subheader("Robot Position Map")

st.write(
    f"Current Robot Location: "
    f"({st.session_state.robot_x}, {st.session_state.robot_y})"
)

st.success("Robot location simulation is active.")
