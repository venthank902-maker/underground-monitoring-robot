
import streamlit as st
from anomaly_model import detect_anomaly

st.set_page_config(
    page_title="AI Anomaly Detection",
    page_icon="🔍",
    layout="wide"
)

# Headline Theme
st.markdown("""
<style>
.title-banner {
    background: linear-gradient(90deg, #071a36, #123d70, #087e8b);
    padding: 22px;
    border-radius: 12px;
    margin-bottom: 25px;
}
.title-banner h1 {
    color: white !important;
    margin: 0;
}
.title-banner p {
    color: #dcecff;
    margin: 5px 0 0 0;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="title-banner">
    <h1>🔍 AI Anomaly Detection</h1>
    <p>Underground Monitoring Robot | Intelligent Data Analysis</p>
</div>
""", unsafe_allow_html=True)

st.info("DEMO MODE | Simulated environmental data analysis")

st.subheader("🌡️ Environmental Input Parameters")

col1, col2, col3 = st.columns(3)

with col1:
    temperature = st.slider(
        "Temperature (°C)", 0, 100, 30
    )

with col2:
    humidity = st.slider(
        "Humidity (%)", 0, 100, 50
    )

with col3:
    gas = st.slider(
        "Gas Level", 0, 100, 30
    )

st.divider()

if st.button("🔍 Analyze with AI", use_container_width=True):

    result = detect_anomaly(
        temperature,
        humidity,
        gas
    )

    st.subheader("🤖 AI Analysis Result")

    if result == "Anomaly Detected":
        st.error("⚠️ ANOMALY DETECTED")
        st.warning(
            "Unusual environmental values identified by the AI model."
        )
    else:
        st.success("✅ NORMAL CONDITION")
        st.info(
            "No anomaly identified by the demo AI model."
        )

st.caption(
    "Experimental demonstration using synthetic training data. "
    "Not a real underground danger detection system."
)
