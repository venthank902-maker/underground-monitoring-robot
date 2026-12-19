
import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import random
import streamlit.components.v1 as components

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Daily and Weekly Report",
    page_icon="📅",
    layout="wide"
)

# ---------------- BLUE THEME ----------------

st.markdown("""
<style>

.stApp {
    background: #f4f7fc;
}

.title-banner {
    background: linear-gradient(
        100deg,
        #071a36,
        #123d70,
        #087e8b
    );
    padding: 24px;
    border-radius: 14px;
    margin-bottom: 22px;
    box-shadow: 0 5px 18px rgba(10,40,80,0.15);
}

.title-banner h1 {
    color: white !important;
    margin: 0;
    font-size: 32px;
}

.title-banner p {
    color: #dcecff;
    margin: 8px 0 0 0;
    font-size: 15px;
}

.metric-card {
    background: white;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #dce8f5;
    box-shadow: 0 3px 12px rgba(20,50,90,0.06);
}

</style>
""", unsafe_allow_html=True)


# ---------------- BLUE HEADING ----------------

st.markdown("""
<div class="title-banner">
    <h1>📅 Daily & Weekly Sensor Report</h1>
    <p>Underground Monitoring Robot | Environmental Data Analytics</p>
</div>
""", unsafe_allow_html=True)


# ---------------- 3D HOLOGRAPHIC CALENDAR ANIMATION ----------------

report_animation = """
<!DOCTYPE html>
<html>
<head>

<style>

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    overflow: hidden;
    background: transparent;
}

.report-scene {
    width: 100%;
    height: 350px;
    position: relative;
    overflow: hidden;
    border-radius: 20px;
    background:
        radial-gradient(
            circle at 50% 45%,
            #174c78,
            #0b294c 55%,
            #06152e 100%
        );
    display: flex;
    justify-content: center;
    align-items: center;
    perspective: 900px;
}

/* BACKGROUND LIGHT */

.light-beam {
    position: absolute;
    width: 350px;
    height: 350px;
    background: radial-gradient(
        circle,
        rgba(0,225,255,0.17),
        transparent 70%
    );
    animation: lightPulse 3s ease-in-out infinite;
}

/* FLOOR GRID */

.floor-grid {
    position: absolute;
    width: 150%;
    height: 180px;
    bottom: -65px;
    background-image:
        linear-gradient(rgba(0,225,255,0.13) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,225,255,0.13) 1px, transparent 1px);
    background-size: 28px 28px;
    transform: rotateX(65deg);
    animation: floorMove 5s linear infinite;
}

/* ORBIT RINGS */

.orbit {
    position: absolute;
    width: 290px;
    height: 110px;
    border: 2px solid rgba(49,224,255,0.7);
    border-radius: 50%;
    transform: rotateX(65deg) rotateZ(-20deg);
    box-shadow: 0 0 15px rgba(0,225,255,0.3);
}

.orbit-one {
    animation: orbitRotate 7s linear infinite;
}

.orbit-two {
    width: 330px;
    height: 140px;
    border-color: rgba(99,255,211,0.5);
    transform: rotateX(65deg) rotateZ(55deg);
    animation: orbitReverse 10s linear infinite;
}

/* 3D CALENDAR */

.calendar-wrapper {
    position: relative;
    width: 125px;
    height: 145px;
    transform-style: preserve-3d;
    animation: calendarFloat 3s ease-in-out infinite;
    z-index: 5;
}

.calendar {
    width: 125px;
    height: 135px;
    position: absolute;
    top: 5px;
    background: linear-gradient(
        145deg,
        #ffffff,
        #c9eaff
    );
    border: 3px solid #6cecff;
    border-radius: 13px;
    box-shadow:
        0 0 22px rgba(0,225,255,0.65),
        inset 0 0 12px rgba(20,100,160,0.15);
    transform: rotateY(-18deg) rotateX(8deg);
    overflow: hidden;
}

/* CALENDAR TOP */

.calendar-top {
    height: 34px;
    background: linear-gradient(
        90deg,
        #0878b9,
        #00c9e8
    );
    display: flex;
    justify-content: center;
    align-items: center;
    color: white;
    font-family: Arial;
    font-size: 13px;
    font-weight: bold;
    letter-spacing: 2px;
}

/* CALENDAR BINDERS */

.binder {
    position: absolute;
    width: 8px;
    height: 20px;
    top: -8px;
    background: #a9f5ff;
    border-radius: 5px;
    z-index: 4;
}

.binder-one {
    left: 25px;
}

.binder-two {
    right: 25px;
}

/* CALENDAR DATE GRID */

.date-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    padding: 14px 15px;
}

.date-grid span {
    background: #b8e9ff;
    height: 13px;
    border-radius: 3px;
}

.date-grid span:nth-child(2),
.date-grid span:nth-child(5),
.date-grid span:nth-child(8) {
    background: #159cdb;
    box-shadow: 0 0 6px #00bfff;
}

/* FLOATING DATA BARS */

.data-bars {
    position: absolute;
    right: calc(50% - 170px);
    bottom: 90px;
    height: 100px;
    display: flex;
    align-items: end;
    gap: 8px;
    transform: perspective(300px) rotateY(-20deg);
}

.bar {
    width: 12px;
    border-radius: 5px 5px 2px 2px;
    background: linear-gradient(
        to top,
        #0878d1,
        #55f3ff
    );
    box-shadow: 0 0 10px rgba(0,225,255,0.5);
    animation: barPulse 1.5s ease-in-out infinite alternate;
}

.bar:nth-child(1) {
    height: 35px;
}

.bar:nth-child(2) {
    height: 65px;
    animation-delay: .3s;
}

.bar:nth-child(3) {
    height: 48px;
    animation-delay: .6s;
}

.bar:nth-child(4) {
    height: 85px;
    animation-delay: .9s;
}

/* FLOATING DATA ICONS */

.data-dot {
    position: absolute;
    width: 9px;
    height: 9px;
    border-radius: 50%;
    background: #5df5ff;
    box-shadow: 0 0 15px #00eaff;
    animation: dotFloat 3s ease-in-out infinite;
}

.dot-one {
    left: 20%;
    top: 25%;
}

.dot-two {
    right: 20%;
    top: 25%;
    animation-delay: 1s;
}

.dot-three {
    left: 28%;
    bottom: 25%;
    animation-delay: 2s;
}

/* ANIMATION LABEL */

.report-label {
    position: absolute;
    bottom: 20px;
    color: #8cefff;
    font-family: Arial;
    font-size: 13px;
    font-weight: bold;
    letter-spacing: 3px;
}

/* KEYFRAMES */

@keyframes calendarFloat {
    0%, 100% {
        transform: translateY(0px) rotateY(-8deg);
    }
    50% {
        transform: translateY(-15px) rotateY(8deg);
    }
}

@keyframes orbitRotate {
    from {
        transform: rotateX(65deg) rotateZ(0deg);
    }
    to {
        transform: rotateX(65deg) rotateZ(360deg);
    }
}

@keyframes orbitReverse {
    from {
        transform: rotateX(65deg) rotateZ(360deg);
    }
    to {
        transform: rotateX(65deg) rotateZ(0deg);
    }
}

@keyframes barPulse {
    from {
        filter: brightness(0.7);
        transform: scaleY(0.8);
    }
    to {
        filter: brightness(1.5);
        transform: scaleY(1.05);
    }
}

@keyframes dotFloat {
    0%, 100% {
        transform: translateY(10px);
        opacity: 0.3;
    }
    50% {
        transform: translateY(-18px);
        opacity: 1;
    }
}

@keyframes lightPulse {
    0%, 100% {
        opacity: 0.4;
        transform: scale(0.8);
    }
    50% {
        opacity: 1;
        transform: scale(1.2);
    }
}

@keyframes floorMove {
    from {
        background-position: 0 0;
    }
    to {
        background-position: 0 28px;
    }
}

</style>

</head>

<body>

<div class="report-scene">

    <div class="light-beam"></div>

    <div class="floor-grid"></div>

    <div class="orbit orbit-one"></div>
    <div class="orbit orbit-two"></div>

    <div class="calendar-wrapper">

        <div class="binder binder-one"></div>
        <div class="binder binder-two"></div>

        <div class="calendar">

            <div class="calendar-top">
                REPORT
            </div>

            <div class="date-grid">
                <span></span><span></span><span></span>
                <span></span><span></span><span></span>
                <span></span><span></span><span></span>
            </div>

        </div>

    </div>

    <div class="data-bars">
        <div class="bar"></div>
        <div class="bar"></div>
        <div class="bar"></div>
        <div class="bar"></div>
    </div>

    <div class="data-dot dot-one"></div>
    <div class="data-dot dot-two"></div>
    <div class="data-dot dot-three"></div>

    <div class="report-label">
        SENSOR REPORT ANALYTICS
    </div>

</div>

</body>
</html>
"""

components.html(
    report_animation,
    height=360,
    scrolling=False
)


# ---------------- INFORMATION ----------------

st.info("Demo Simulation - Not real sensor data")


# ---------------- SESSION STATE ----------------

if "report_data" not in st.session_state:

    data = []

    for i in range(7):

        data.append({
            "Date": (
                datetime.now() - timedelta(days=6-i)
            ).strftime("%Y-%m-%d"),

            "Temperature": random.randint(25, 40),

            "Humidity": random.randint(40, 90),

            "Gas Level": random.randint(20, 100)
        })

    st.session_state.report_data = data


df = pd.DataFrame(st.session_state.report_data)


# ---------------- REPORT SELECTION ----------------

st.subheader("📊 Report Selection")

choice = st.selectbox(
    "Select Report",
    ["Daily Report", "Weekly Report"]
)

if choice == "Daily Report":
    report = df.tail(1)
else:
    report = df


# ---------------- REPORT SUMMARY ----------------

st.markdown("---")

st.subheader(choice)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Average Temperature",
    f"{report['Temperature'].mean():.1f} °C"
)

col2.metric(
    "Average Humidity",
    f"{report['Humidity'].mean():.1f} %"
)

col3.metric(
    "Average Gas Level",
    f"{report['Gas Level'].mean():.1f}"
)


# ---------------- SENSOR DATA ----------------

st.markdown("---")

st.subheader("📋 Sensor Data")

st.dataframe(
    report,
    use_container_width=True,
    hide_index=True
)


# ---------------- SENSOR TRENDS ----------------

st.markdown("---")

st.subheader("📈 Sensor Trends")

tab1, tab2, tab3 = st.tabs([
    "🌡️ Temperature",
    "💧 Humidity",
    "☁️ Gas Level"
])

with tab1:
    st.line_chart(
        report.set_index("Date")[["Temperature"]],
        height=250
    )

with tab2:
    st.line_chart(
        report.set_index("Date")[["Humidity"]],
        height=250
    )

with tab3:
    st.line_chart(
        report.set_index("Date")[["Gas Level"]],
        height=250
    )


# ---------------- DOWNLOAD REPORT ----------------

st.markdown("---")

csv = report.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    "📥 Download Report (CSV)",
    data=csv,
    file_name="underground_sensor_report.csv",
    mime="text/csv",
    use_container_width=True
)


# ---------------- FOOTER ----------------

st.caption(
    "Sample demonstration data only. "
    "Values are randomly generated and are not actual sensor measurements."
)
