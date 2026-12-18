
import streamlit as st

st.set_page_config(
    page_title="AI Structural Damage Detection",
    page_icon="🏗️",
    layout="wide"
)

st.title("🏗️ AI Structural Damage Detection")
st.subheader("Underground Structure Monitoring")

st.info("Demo Simulation - Not real sensor data")

st.write("Adjust the values to simulate structural conditions.")

crack = st.slider(
    "Wall Crack Level (%)",
    0, 100, 20
)

ceiling = st.slider(
    "Ceiling Damage Level (%)",
    0, 100, 15
)

leakage = st.slider(
    "Water Leakage Level (%)",
    0, 100, 10
)

risk_score = (crack + ceiling + leakage) / 3

st.metric(
    "Structural Risk Score",
    f"{risk_score:.1f}%"
)

st.progress(int(risk_score))

if risk_score >= 70:
    st.error("High Risk - Inspection Required")
elif risk_score >= 40:
    st.warning("Medium Risk - Monitor Carefully")
else:
    st.success("Low Risk - Demo Status Normal")

st.caption(
    "This is a project demonstration only, "
    "not a real structural safety assessment."
)
