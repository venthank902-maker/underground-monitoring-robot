
import streamlit as st

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Developer Team",
    page_icon="👩‍💻",
    layout="wide"
)

# ---------------- BLUE THEME ----------------

st.markdown("""
<style>

.stApp {
    background: #f4f7fc;
}

.developer-banner {
    background: linear-gradient(
        110deg,
        #071a36,
        #123d70,
        #087e8b
    );
    padding: 28px;
    border-radius: 15px;
    margin-bottom: 25px;
    box-shadow: 0 5px 18px rgba(10,40,80,0.15);
}

.developer-banner h1 {
    color: white !important;
    margin: 0;
    font-size: 32px;
}

.developer-banner p {
    color: #dcecff;
    margin-top: 8px;
}

.section-card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #dce8f5;
    box-shadow: 0 3px 12px rgba(20,50,90,0.06);
    margin-bottom: 18px;
}

.section-title {
    color: #123d70;
    font-size: 21px;
    font-weight: bold;
    margin-bottom: 12px;
}

.team-member {
    background: linear-gradient(
        100deg,
        #e8f4ff,
        #f4faff
    );
    border-left: 5px solid #087eaa;
    padding: 13px 18px;
    border-radius: 9px;
    margin: 10px 0;
    color: #123d70;
    font-size: 17px;
    font-weight: bold;
}

.project-footer {
    background: linear-gradient(
        100deg,
        #071a36,
        #123d70
    );
    padding: 18px;
    border-radius: 12px;
    text-align: center;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="developer-banner">
    <h1>👩‍💻 Meet Our Developer Team</h1>
    <p>
        Underground Monitoring Robot |
        Project Developers & Overview
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------- PROJECT OVERVIEW ----------------

st.markdown("""
<div class="section-card">

<div class="section-title">
🤖 Project Overview
</div>

<p>
The <b>Underground Monitoring Robot</b> is a
software-based smart monitoring system designed
to demonstrate underground environmental monitoring
and robot operations.
</p>

<p>
The system provides simulated sensor readings,
monitoring dashboards, robot control interfaces
and AI-based analysis features through a web application.
</p>

</div>
""", unsafe_allow_html=True)


# ---------------- PROJECT OBJECTIVES ----------------

st.markdown("""
<div class="section-card">

<div class="section-title">
🎯 Project Objectives
</div>

- Monitor underground environmental conditions.
- Display temperature, humidity and gas levels.
- Demonstrate robot movement and obstacle detection.
- Analyse environmental risks using software models.
- Generate sensor history and reports.
- Provide a user-friendly monitoring dashboard.

</div>
""", unsafe_allow_html=True)


# ---------------- MAIN FEATURES ----------------

st.markdown("""
<div class="section-card">

<div class="section-title">
⚙️ Main Project Features
</div>

- 🌡️ Temperature Monitoring
- 💧 Humidity Monitoring
- 🌫️ Gas Monitoring
- 🚨 Emergency Notification
- 🤖 Robot Control
- 🎯 Obstacle Detection
- 📷 Live Camera Monitoring Interface
- 🧭 Robot Location Tracking
- 🧠 AI Risk Prediction
- 🔍 AI Anomaly Detection
- 📊 Sensor History & Analytics
- 📅 Daily and Weekly Reports
- 🔧 AI Predictive Maintenance

</div>
""", unsafe_allow_html=True)


# ---------------- TECHNOLOGIES ----------------

st.markdown("""
<div class="section-card">

<div class="section-title">
💻 Technologies Used
</div>

- Python – Main Programming Language
- Streamlit – Web Application Development
- Pandas – Data Handling and Analysis
- NumPy – Numerical Operations
- Scikit-learn – Machine Learning
- Supabase – Authentication and Database
- HTML & CSS – Interface Design and Animation
- GitHub – Source Code Management
- Streamlit Cloud – Application Deployment

</div>
""", unsafe_allow_html=True)


# ---------------- DEVELOPER TEAM ----------------

st.markdown("""
<div class="section-card">

<div class="section-title">
👩‍💻 Our Developer Team
</div>

<p>
Meet the team behind the Underground Monitoring Robot project.
</p>

<div class="team-member">01. AJITHA</div>

<div class="team-member">02. DEVADHARSHINI</div>

<div class="team-member">03. INDHUMATHI</div>

<div class="team-member">04. KANIMOZHI</div>

<div class="team-member">05. SANTHIYA</div>

</div>
""", unsafe_allow_html=True)


# ---------------- FOOTER ----------------

st.markdown("""
<div class="project-footer">
    <h3>🤖 Underground Monitoring Robot</h3>
    <p>SMART MONITORING SYSTEM</p>
    <p>Developed by Our Team</p>
</div>
""", unsafe_allow_html=True)

st.caption(
    "Project demonstration using simulated sensor data. "
    "No physical underground robot or real sensors are connected."
)
