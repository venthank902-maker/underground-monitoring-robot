
import streamlit as st
from ai_model import predict_risk

st.set_page_config(
    page_title="AI Risk Prediction",
    page_icon="🧠",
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
    <h1>🧠 AI Risk Prediction</h1>
    <p>Underground Monitoring Robot | Intelligent Risk Analysis</p>
</div>
""", unsafe_allow_html=True)

st.info("DEMO MODE | AI prediction using simulated environmental data")

st.subheader("🌡️ Environmental Input Parameters")

col1, col2 = st.columns(2)

with col1:
    temperature = st.slider(
        "Temperature (°C)", 0, 100, 30
    )
    humidity = st.slider(
        "Humidity (%)", 0, 100, 50
    )

with col2:
    gas = st.slider(
        "Gas Level", 0, 100, 30
    )
    obstacle = st.slider(
        "Obstacle Distance (cm)", 0, 200, 100
    )

st.divider()

if st.button("🔍 Predict Underground Risk", use_container_width=True):

    risk, confidence = predict_risk(
        temperature, humidity, gas, obstacle
    )

    st.subheader("🤖 AI Prediction Result")

    if risk == "High":
        st.error("🚨 HIGH RISK DETECTED")

    elif risk == "Medium":
        st.warning("⚠️ MEDIUM RISK DETECTED")

    else:
        st.success("✅ LOW RISK")

    st.metric("Prediction Confidence", f"{confidence:.2%}")

st.caption(
    "Experimental demonstration using synthetic training data. "
    "Not intended for real underground safety decisions."
)
