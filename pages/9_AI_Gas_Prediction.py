
import streamlit as st
import pandas as pd
import streamlit.components.v1 as components
from gas_prediction import predict_gas_trend

st.set_page_config(
    page_title="AI Gas Prediction",
    page_icon="🌫️",
    layout="wide"
)

# ---------------- HEADLINE THEME ----------------

st.markdown("""
<style>

.stApp {
    background: #f2f8ff;
}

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


# ---------------- PAGE TITLE ----------------

st.markdown("""
<div class="title-banner">
    <h1>🌫️ AI Gas Trend Prediction</h1>
    <p>Underground Monitoring Robot | Intelligent Gas Analysis</p>
</div>
""", unsafe_allow_html=True)


# ---------------- 3D GAS ANIMATION ----------------

gas_animation = """
<!DOCTYPE html>
<html>
<head>

<style>

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    padding: 0;
    background: transparent;
    overflow: hidden;
}

.gas-container {
    width: 100%;
    height: 320px;
    background: linear-gradient(135deg, #06172e, #103b58, #07546b);
    border-radius: 22px;
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    perspective: 1000px;
    overflow: hidden;
    box-shadow: 0 10px 30px rgba(0,0,0,0.2);
}

/* RADAR RINGS */

.gas-ring {
    position: absolute;
    width: 230px;
    height: 230px;
    border: 2px solid rgba(0, 255, 200, 0.5);
    border-radius: 50%;
    animation: ringPulse 3s ease-in-out infinite;
    box-shadow: 0 0 20px rgba(0,255,200,0.3);
}

.gas-ring.second {
    width: 170px;
    height: 170px;
    animation-delay: 1s;
}

.gas-ring.third {
    width: 110px;
    height: 110px;
    animation-delay: 2s;
}

/* RADAR SCANNER */

.gas-scan {
    position: absolute;
    width: 230px;
    height: 230px;
    border-radius: 50%;
    background: conic-gradient(
        from 0deg,
        transparent 0deg,
        rgba(0,255,200,0.4) 50deg,
        transparent 100deg
    );
    animation: radarRotate 4s linear infinite;
}

/* 3D GAS CLOUD */

.gas-cloud {
    position: relative;
    z-index: 3;
    font-size: 115px;
    line-height: 1;
    animation: cloudFloat 3s ease-in-out infinite;
    filter: drop-shadow(0 0 20px #00e5cc)
            drop-shadow(0 0 35px rgba(0,255,200,0.4));
}

/* FLOATING GAS PARTICLES */

.gas-particle {
    position: absolute;
    width: 13px;
    height: 13px;
    border-radius: 50%;
    background: #67ffe5;
    box-shadow: 0 0 15px #00ffe0;
    opacity: 0;
    animation: particleFloat 3s ease-in-out infinite;
}

.particle-one {
    left: 25%;
    top: 55%;
}

.particle-two {
    left: 38%;
    top: 35%;
    animation-delay: 0.7s;
}

.particle-three {
    right: 28%;
    top: 45%;
    animation-delay: 1.2s;
}

.particle-four {
    right: 38%;
    bottom: 25%;
    animation-delay: 1.8s;
}

/* LABEL */

.gas-label {
    position: absolute;
    bottom: 22px;
    color: #67ffe5;
    font-family: Arial, sans-serif;
    font-size: 15px;
    font-weight: bold;
    letter-spacing: 3px;
}

/* ANIMATIONS */

@keyframes cloudFloat {

    0% {
        transform: rotateY(-18deg) translateY(0) scale(1);
    }

    50% {
        transform: rotateY(18deg) translateY(-18px) scale(1.1);
    }

    100% {
        transform: rotateY(-18deg) translateY(0) scale(1);
    }

}

@keyframes ringPulse {

    0% {
        transform: scale(0.7);
        opacity: 0.2;
    }

    50% {
        transform: scale(1.1);
        opacity: 0.8;
    }

    100% {
        transform: scale(0.7);
        opacity: 0.2;
    }

}

@keyframes radarRotate {

    from {
        transform: rotate(0deg);
    }

    to {
        transform: rotate(360deg);
    }

}

@keyframes particleFloat {

    0% {
        transform: translateY(25px) scale(0.5);
        opacity: 0;
    }

    50% {
        transform: translateY(-20px) scale(1.2);
        opacity: 1;
    }

    100% {
        transform: translateY(-55px) scale(0.5);
        opacity: 0;
    }

}

</style>

</head>

<body>

<div class="gas-container">

    <div class="gas-ring"></div>

    <div class="gas-ring second"></div>

    <div class="gas-ring third"></div>

    <div class="gas-scan"></div>

    <div class="gas-particle particle-one"></div>

    <div class="gas-particle particle-two"></div>

    <div class="gas-particle particle-three"></div>

    <div class="gas-particle particle-four"></div>

    <div class="gas-cloud">
        ☁️
    </div>

    <div class="gas-label">
        AI GAS TREND ANALYSIS
    </div>

</div>

</body>
</html>
"""

components.html(
    gas_animation,
    height=330,
    scrolling=False
)


# ---------------- DEMO MODE ----------------

st.info("DEMO MODE | Prediction using sample gas readings")


# ---------------- PREVIOUS GAS READINGS ----------------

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


# ---------------- GAS READING HISTORY ----------------

st.subheader("📈 Gas Reading History")

history_df = pd.DataFrame({
    "Reading": range(1, 6),
    "Gas Level": gas_history
})

st.line_chart(
    history_df.set_index("Reading")
)

st.divider()


# ---------------- AI GAS TREND PREDICTION ----------------

if st.button(
    "🔮 Predict Gas Trend",
    use_container_width=True
):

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

            st.warning(
                "⚠️ Gas level is showing an increasing trend."
            )

        elif trend == "Decreasing":

            st.success(
                "✅ Gas level is showing a decreasing trend."
            )

        else:

            st.info(
                "Gas level is showing a stable trend."
            )

    except Exception as e:

        st.error(f"Prediction Error: {e}")


st.divider()


# ---------------- FOOTER ----------------

st.caption(
    "Experimental AI demonstration using entered sample readings. "
    "Not a real gas leakage detection or safety system."
)
