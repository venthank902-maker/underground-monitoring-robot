
import streamlit as st

st.set_page_config(
    page_title="AI Toxic Gas Detection",
    page_icon="☣️",
    layout="wide"
)

st.title("☣️ AI Toxic Gas Detection")
st.subheader("Underground Environmental Safety")

st.info("Demo Simulation - Not connected to real gas sensors.")

st.markdown("### Gas Sensor Readings")

col1, col2, col3 = st.columns(3)

with col1:
    oxygen = st.slider("Oxygen Level (%)", 0, 30, 21)

with col2:
    carbon_monoxide = st.slider(
        "Carbon Monoxide (ppm)", 0, 100, 5
    )

with col3:
    methane = st.slider("Methane Level (%)", 0, 100, 1)

st.markdown("### AI Safety Analysis")

if oxygen < 19.5 or carbon_monoxide >= 35 or methane >= 1:
    st.error("🚨 HIGH RISK - Unsafe Environment")
    st.warning("Safety inspection required.")
elif oxygen < 20.5 or carbon_monoxide >= 9:
    st.warning("⚠️ WARNING - Environmental Risk")
else:
    st.success("🟢 Normal simulated readings")

st.caption(
    "Simulation only. These are illustrative thresholds, "
    "not certified safety limits. Do not use this demo "
    "to determine whether an underground area is safe."
)
