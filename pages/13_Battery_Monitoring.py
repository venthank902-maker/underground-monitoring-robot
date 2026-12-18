import streamlit as st
import random

st.set_page_config(
    page_title="Battery Monitoring",
    page_icon="🔋",
    layout="wide"
)

st.title("🔋 Robot Battery Monitoring")
st.subheader("Battery Status Dashboard")

if "battery" not in st.session_state:
    st.session_state.battery = 85

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Battery Percentage",
        f"{st.session_state.battery}%"
    )

with col2:
    if st.session_state.battery > 50:
        st.success("Battery Status: Good")
    elif st.session_state.battery > 20:
        st.warning("Battery Status: Medium")
    else:
        st.error("Low Battery Alert!")

st.progress(st.session_state.battery)

if st.button("🔋 Simulate Battery Usage"):
    st.session_state.battery = max(
        0, st.session_state.battery - random.randint(5, 10)
    )
    st.rerun()

if st.button("⚡ Recharge Battery"):
    st.session_state.battery = 100
    st.rerun()

st.info("Demo simulation - Not real robot battery data.")
