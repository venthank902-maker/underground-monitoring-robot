import streamlit as st
import datetime

st.set_page_config(
    page_title="Live Camera Monitoring",
    page_icon="📷",
    layout="wide"
)

st.title("📷 Live Camera Monitoring")
st.subheader("Underground Robot Camera Dashboard")

st.info("Demo Simulation - No real camera connected.")

st.camera_input("Capture Image")

st.subheader("Camera Status")

col1, col2 = st.columns(2)

with col1:
    st.success("Camera System: Ready")

with col2:
    st.info("Mode: Manual Capture")

st.write("Current Date and Time:")
st.write(datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
