

import streamlit as st

st.set_page_config(
    page_title="Help & User Guide",
    page_icon="❓",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

.main-title {
    background: linear-gradient(90deg, #0B3D91, #2196F3);
    padding: 25px;
    border-radius: 15px;
    color: white;
    text-align: center;
    font-size: 35px;
    font-weight: bold;
    box-shadow: 0 5px 20px rgba(0,100,255,0.25);
}

.subtitle {
    text-align: center;
    color: #8AB4F8;
    font-size: 16px;
    margin-top: 12px;
    margin-bottom: 25px;
}

.help-card {
    background: linear-gradient(135deg, #102B50, #174B80);
    padding: 20px;
    border-radius: 14px;
    border-left: 5px solid #38BDF8;
    margin-bottom: 15px;
    color: white;
    transition: 0.3s;
}

.help-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 8px 20px rgba(0,150,255,0.2);
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<div class="main-title">
    ❓ Help & User Guide
</div>
<div class="subtitle">
    Underground Monitoring Robot - User Support Center
</div>
""", unsafe_allow_html=True)

st.write("")

# ==================================================
# 1. HOW TO USE THE SYSTEM
# ==================================================

st.markdown("## 📘 How to Use the System")

st.markdown("""
<div class="help-card">
    <h3>Step-by-Step User Instructions</h3>
    <p>Follow these steps to operate the monitoring system.</p>
</div>
""", unsafe_allow_html=True)

with st.expander("🔐 1. Login to the System"):
    st.write("""
    - Open the Underground Monitoring Robot application.
    - Enter your username and password.
    - Click the Login button.
    - After successful login, the Home Dashboard will open.
    """)

with st.expander("📊 2. Using the Dashboard"):
    st.write("""
    - View the overall system status.
    - Check the monitoring information.
    - Navigate through the available pages using the sidebar.
    """)

with st.expander("🌡️ 3. Environmental Monitoring"):
    st.write("""
    - Open Temperature to view temperature readings.
    - Open Humidity to view humidity readings.
    - Open Gas Monitoring to view gas level readings.
    - Check the Alert page for warning conditions.
    """)

with st.expander("🤖 4. Robot Operations"):
    st.write("""
    - Open Robot Control to view simulated robot operations.
    - Open Obstacle Detection to view obstacle detection results.
    - Open Battery Monitoring to check the simulated battery status.
    - Open Robot Location to view the simulated robot location.
    """)

with st.expander("🧠 5. AI Features"):
    st.write("""
    - AI Risk Prediction estimates risk based on available readings.
    - AI Anomaly Detection identifies unusual sensor values.
    - AI Gas Prediction estimates future gas trends.
    - AI Smart Navigation demonstrates navigation decisions.
    - Other AI pages demonstrate predictive monitoring features.
    """)

# ==================================================
# 2. FAQ
# ==================================================

st.markdown("---")
st.markdown("## 💬 Frequently Asked Questions")

with st.expander("❓ What is Underground Monitoring Robot?"):
    st.write("""
    It is a software-based monitoring system designed to demonstrate
    underground environmental monitoring and robot operations.
    """)

with st.expander("🌡️ How does temperature monitoring work?"):
    st.write("""
    The application displays simulated temperature readings
    through the Temperature Monitoring page.
    """)

with st.expander("💧 How does humidity monitoring work?"):
    st.write("""
    The Humidity page displays simulated humidity readings
    and related monitoring information.
    """)

with st.expander("☁️ How does gas detection work?"):
    st.write("""
    The Gas Monitoring page displays simulated gas readings
    and warning information based on programmed conditions.
    """)

with st.expander("🧠 What is AI Risk Prediction?"):
    st.write("""
    It demonstrates how sensor information can be used
    to estimate possible risk conditions.
    """)

with st.expander("📷 Why is the camera not opening?"):
    st.write("""
    - Check browser camera permission.
    - Allow camera access for the application.
    - Check whether a webcam is connected.
    - Refresh the application and try again.
    """)

with st.expander("🔋 Does the robot use a real battery?"):
    st.write("""
    No. Battery information is simulated for demonstration.
    No physical robot battery is connected.
    """)

# ==================================================
# 3. TROUBLESHOOTING
# ==================================================

st.markdown("---")
st.markdown("## 🛠️ Troubleshooting")

st.markdown("""
<div class="help-card">
    <h3>Common Problems & Solutions</h3>
    <p>Find solutions to common application issues.</p>
</div>
""", unsafe_allow_html=True)

with st.expander("🔐 Login Error"):
    st.write("""
    - Check the username and password.
    - Make sure the login details are correct.
    - Refresh the application and try again.
    """)

with st.expander("📄 Page Not Opening"):
    st.write("""
    - Check the page file name.
    - Check whether the page is registered in app.py.
    - Verify that the sidebar page link is correct.
    - Restart or refresh the application.
    """)

with st.expander("📈 Graph Not Displaying"):
    st.write("""
    - Refresh the page.
    - Check whether sensor data is available.
    - Wait for the next simulated reading.
    - Check the application code for errors.
    """)

with st.expander("📷 Camera Permission Problem"):
    st.write("""
    - Click the lock or site information icon near the browser address.
    - Open Site permissions.
    - Set Camera permission to Allow.
    - Reload the application.
    """)

with st.expander("⚠️ Application Error"):
    st.write("""
    - Check the terminal for error messages.
    - Verify Python dependencies.
    - Check the Streamlit Cloud deployment logs.
    - Restart the application after fixing the error.
    """)

# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown("""
<div style="
    text-align:center;
    padding:18px;
    color:#8AB4F8;
    font-size:14px;
">
    <b>Underground Monitoring Robot</b><br>
    Help & User Guide | Software Demo Simulation
</div>
""", unsafe_allow_html=True)
