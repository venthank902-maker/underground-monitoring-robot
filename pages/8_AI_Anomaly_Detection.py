
import streamlit as st
from anomaly_model import detect_anomaly

st.set_page_config(
    page_title="AI Anomaly Detection",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI-Based Anomaly Detection")
st.caption("Underground Monitoring Robot - AI Module")

st.markdown("""
This AI module analyzes simulated environmental values
and identifies unusual patterns.
""")

st.divider()

st.subheader("🌡️ Environmental Input Values")

col1, col2, col3 = st.columns(3)

with col1:
    temperature = st.slider(
        "Temperature (°C)",
        0, 100, 30
    )

with col2:
    humidity = st.slider(
        "Humidity (%)",
        0, 100, 50
    )

with col3:
    gas = st.slider(
        "Gas Level",
        0, 100, 30
    )

st.divider()

if st.button("🔍 Analyze with AI", use_container_width=True):

    result = detect_anomaly(
        temperature,
        humidity,
        gas
    )

    st.subheader("AI Analysis Result")

    if result == "Anomaly Detected":
        st.error("⚠️ Anomaly Detected!")
        st.warning(
            "Unusual environmental values identified."
        )
    else:
        st.success("✅ Normal Condition")
        st.info(
            "No anomaly identified by the demo model."
        )

st.divider()

st.caption(
    "Note: This is an experimental AI simulation using demo data. "
    "It is not a real underground safety detection system."
)
