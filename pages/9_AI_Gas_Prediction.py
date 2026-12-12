
import streamlit as st
import pandas as pd
from gas_prediction import predict_gas_trend

st.set_page_config(
    page_title="AI Gas Prediction",
    page_icon="🌫️",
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
    <h1>🌫️ AI Gas Trend Prediction</h1>
    <p>Underground Monitoring Robot | Intelligent Gas Analysis</p>
</div>
""", unsafe_allow_html=True)

st.info("DEMO MODE | Prediction using sample gas readings")

st.subheader("📊 Previous Gas Readings")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    g1 = st.number_input("Reading 1", 0, 100, 20)

with col2:
    g2 = st.number_input("Reading 2", 0, 100, 25)

with col3:
    g3 = st.number_input("Reading 3", 0, 100, 30)

with col4:
    g4 = st.number_input("Reading 4", 0, 100, 35)

with col5:
    g5 = st.number_input("Reading 5", 0, 100, 40)

gas_history = [g1, g2, g3, g4, g5]

st.divider()

st.subheader("📈 Gas Reading History")

history_df = pd.DataFrame({
    "Reading": range(1, 6),
    "Gas Level": gas_history
})

st.line_chart(
    history_df.set_index("Reading")
)

st.divider()

if st.button("🔮 Predict Gas Trend", use_container_width=True):

    try:
        predicted_gas, trend = predict_gas_trend(gas_history)

        st.subheader("🤖 AI Prediction Result")

        c1, c2 = st.columns(2)

        with c1:
            st.metric(
                "Predicted Next Gas Level",
                predicted_gas
            )

        with c2:
            st.metric(
                "Gas Trend",
                trend
            )

        if trend == "Increasing":
            st.warning("⚠️ Gas level is showing an increasing trend.")

        elif trend == "Decreasing":
            st.success("✅ Gas level is showing a decreasing trend.")

        else:
            st.info("Gas level is showing a stable trend.")

    except Exception as e:
        st.error(f"Prediction Error: {e}")

st.divider()

st.caption(
    "Experimental AI demonstration using entered sample readings. "
    "Not a real gas leakage detection or safety system."
)

