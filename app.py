import streamlit as st
import random

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Underground Monitoring Robot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- SESSION STATE ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""


# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

.stApp {
    background: #f4f7fc;
}
/* Keep Sidebar Title Colors Same on All Pages */
section[data-testid="stSidebar"] h2 {
    color: #ffffff !important;
}

section[data-testid="stSidebar"] h2 span {
    color: #20c9ef !important;
}

section[data-testid="stSidebar"] p {
    color: #a9c5e8 !important;
}

/* Sidebar background */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101d38, #172d50);
}

/* Sidebar normal text */
section[data-testid="stSidebar"]
[data-testid="stMarkdownContainer"] p {
    color: white !important;
}

/* System Online box */
section[data-testid="stSidebar"] [data-testid="stAlert"] {
    background: #dcfce7 !important;
    border: 1px solid #86efac !important;
    border-radius: 10px !important;
}

/* System Online text */
section[data-testid="stSidebar"] [data-testid="stAlert"] p {
    color: #166534 !important;
    font-weight: 600 !important;
}

/* Custom category headings */
.sidebar-heading {
    color: #9bb9df !important;
    font-size: 11px !important;
    font-weight: 600 !important;
    letter-spacing: 0.7px;
    text-transform: uppercase;
    margin-top: 13px;
    margin-bottom: 3px;
    padding-left: 5px;
}

/* Main headings */
h1, h2, h3 {
    color: #123d70;
}

/* Input fields */
.stTextInput input {
    border-radius: 10px;
    border: 1px solid #cbd5e1;
    padding: 12px;
}

/* Buttons */
.stButton button,
.stFormSubmitButton button {
    background: linear-gradient(90deg, #1269e8, #08a5d8);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 22px;
    font-weight: bold;
}

/* Login card */
.login-card {
    background: white;
    padding: 30px;
    border-radius: 18px;
    box-shadow: 0 5px 25px rgba(20, 50, 90, 0.10);
}

/* Hero section */
.hero {
    background: linear-gradient(135deg, #10264a, #087eaa);
    color: white;
    padding: 40px 20px;
    border-radius: 18px;
    min-height: 410px;
    text-align: center;
}

.hero h1 {
    color: white;
    font-size: 32px;
}

.hero p {
    color: #e0f2fe;
    font-size: 16px;
}

/* Feature cards */
.feature-card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #e1eaf5;
    box-shadow: 0 3px 12px rgba(20, 50, 90, 0.06);
    min-height: 130px;
}

.feature-card h3 {
    font-size: 18px;
}

.feature-card p {
    color: #52647c;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HOME PAGE ----------------
def home_page():

    st.markdown("""
    <h1>🏠 Underground Monitoring Dashboard</h1>
    <p style="color:#64748b;font-size:16px;">
        Welcome to the Underground Environmental Monitoring System
    </p>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div style="text-align:center;padding:20px;">
       <div style="font-size:100px;display:inline-block;animation:robotmove 2s ease-in-out infinite alternate;">🤖
        </div>
        <h3>Underground Robot is Active</h3>
        <p>Monitoring Underground Environment</p>
    </div>
    <style>
    @keyframes robotmove {
        from { transform: translateX(-70px); }
        to { transform: translateX(70px); }
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div style="
        background:linear-gradient(100deg,#123d70,#087eaa);
        padding:30px;
        border-radius:16px;
        color:white;
        margin-bottom:25px;">
        <h2 style="color:white;">
            Welcome, {st.session_state.username}! 👋
        </h2>
        <p style="color:#e0f2fe;font-size:16px;">
            Monitor underground environmental conditions,
            simulate robot operations and analyze data using AI.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    cards = [
        ("🌡️", "Environmental Monitoring",
         "Temperature, Humidity and Gas monitoring"),
        ("🚨", "Smart Alerts",
         "Monitor simulated warning conditions"),
        ("🤖", "Robot Operations",
         "Control and simulate robot movement"),
        ("🧠", "AI Analysis",
         "Risk prediction and anomaly detection")
    ]

    for column, card in zip(
        [col1, col2, col3, col4], cards
    ):
        with column:
            st.markdown(f"""
            <div class="feature-card">
                <div style="font-size:32px;">{card[0]}</div>
                <h3>{card[1]}</h3>
                <p>{card[2]}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.subheader("⚙️ System Overview")

    st.info(
        "This project demonstrates environmental monitoring "
        "and robot operations using simulated data. "
        "It does not use physical sensors or a real robot."
    )


# ---------------- LOGIN PAGE ----------------
def login_page():

    st.markdown("<br><br>", unsafe_allow_html=True)

    left, right = st.columns([1, 1.1], gap="large")

    with left:
        st.markdown("""
        <div class="hero">
            <div style="font-size:90px;">🤖</div>
            <h1>Underground<br>Monitoring Robot</h1>
            <h3 style="color:#38d9ff;">
                Monitor • Analyze • Stay Safe
            </h3>
            <hr style="border-color:#5a789c;">
            <p>
                A software-based underground environmental
                monitoring and robotic control simulation.
            </p>
            <br>
            <div style="font-size:35px;">🌡️ 💧 🔥 🚨</div>
            <p>Smart Monitoring | AI Analysis | Robot Simulation</p>
        </div>
        """, unsafe_allow_html=True)

    with right:
        st.markdown("""
        <div class="login-card">
            <h1 style="text-align:center;">
                🔐 Welcome Back
            </h1>
            <p style="text-align:center;color:#64748b;">
                Login to access the monitoring system
            </p>
        """, unsafe_allow_html=True)

        with st.form("login_form"):

            username = st.text_input(
                "Username",
                placeholder="Enter your username"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password"
            )

            login_button = st.form_submit_button(
                "🔑 Login",
                use_container_width=True
            )

            if login_button:

                if username == "admin" and password == "robot123":

                    st.session_state.logged_in = True
                    st.session_state.username = username

                    st.success("Login successful!")
                    st.rerun()

                else:
                    st.error("Invalid username or password.")

        st.markdown("""
            <hr>
            <p style="text-align:center;color:#64748b;">
                Underground Monitoring Robot Project
            </p>
            </div>
        """, unsafe_allow_html=True)


# ---------------- PAGE OBJECTS ----------------
home = st.Page(
    home_page,
    title="Home",
    url_path="home",
    icon="🏠",
    default=True
)

temperature = st.Page(
    "pages/1_Temperature.py",
    title="Temperature",
    icon="🌡️"
)

humidity = st.Page(
    "pages/2_Humidity.py",
    title="Humidity",
    icon="💧"
)

gas = st.Page(
    "pages/3_Gas.py",
    title="Gas",
    icon="🔥"
)

alert = st.Page(
    "pages/4_Alert.py",
    title="Alert",
    icon="🚨"
)

robot = st.Page(
    "pages/5_Robot_Control.py",
    title="Robot Control",
    icon="🤖"
)

obstacle = st.Page(
    "pages/6_Obstacle_Detection.py",
    title="Obstacle Detection",
    icon="🎯"
)

risk = st.Page(
    "pages/7_AI_Risk_Prediction.py",
    title="AI Risk Prediction",
    icon="📊"
)

anomaly = st.Page(
    "pages/8_AI_Anomaly_Detection.py",
    title="AI Anomaly Detection",
    icon="🔍"
)

gas_prediction = st.Page(
    "pages/9_AI_Gas_Prediction.py",
    title="AI Gas Prediction",
    icon="📈"
)

history = st.Page(
    "pages/10_Sensor_History.py",
    title="Sensor History",
    icon="📊"
)

trend = st.Page(
    "pages/11_AI_Sensor_Trend_Analysis.py",
    title="AI Sensor Trend Analysis",
    icon="📈"
)

smart_navigation = st.Page(
    "pages/12_AI_Smart_Navigation.py",
    title="AI Smart Navigation",
    icon="🧭"
)

toxic_gas = st.Page(
    "pages/17_AI_Toxic_Gas_Detection.py",
    title="AI Toxic Gas Detection",
    icon="☣️"
)

structural = st.Page(
    "pages/18_AI_Structural_Damage.py",
    title="AI Structural Damage Detection",
    icon="🏗️"
)

maintenance = st.Page(
    "pages/20_AI_Predictive_Maintenance.py",
    title="AI Predictive Maintenance",
    icon="🔧"
)

report = st.Page(
    "pages/21_Daily_Weekly_Report.py",
    title="Daily & Weekly Report",
    icon="📅"
)

dashboard = st.Page(
    "pages/19_Real_Time_Sensor_Dashboard.py",
    title="Real-Time Sensor Dashboard",
    icon="📊"
)

battery = st.Page(
    "pages/13_Battery_Monitoring.py",
    title="Battery Monitoring",
    icon="🔋"
)

location = st.Page(
    "pages/16_Robot_Location.py",
    title="Robot Location Tracking",
    icon="🧭"
)

camera = st.Page(
    "pages/14_Live_Camera.py",
    title="Live Camera Monitoring",
    icon="📷"
)

emergency = st.Page(
    "pages/15_Emergency_Notification.py",
    title="Emergency Notification",
    icon="🚨"
)


# ---------------- REGISTER NAVIGATION ----------------
navigation = st.navigation(
    [
        home,
        temperature,
        humidity,
        gas,
        alert,
        robot,
        obstacle,
        risk,
        anomaly,
        gas_prediction,
        history,
        trend,
        smart_navigation,
        battery,
        camera,
        location,
        emergency,
        toxic_gas,
        structural,
        dashboard,
        maintenance,
        report
    ],
    position="hidden"
)


# ---------------- LOGIN CHECK ----------------
if not st.session_state.logged_in:

    login_page()
    st.stop()


# ---------------- CUSTOM SIDEBAR ----------------
with st.sidebar:

    st.markdown("""
    <div style="text-align:center;padding:10px 5px 20px;">
        <div style="font-size:60px;">🤖</div>
        <h2 style="color:white;font-size:20px;">
            Underground<br>
            Monitoring <span style="color:#20c9ef;">Robot</span>
        </h2>
        <p style="color:#a9c5e8;font-size:11px;">
            SMART MONITORING SYSTEM
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Home
    st.page_link(home, label="Home", icon="🏠")

    # Environmental Monitoring
    st.markdown(
        '<div class="sidebar-heading">Environmental Monitoring</div>',
        unsafe_allow_html=True
    )

    st.page_link(temperature, label="Temperature", icon="🌡️")
    st.page_link(humidity, label="Humidity", icon="💧")
    st.page_link(gas, label="Gas", icon="🔥")
    st.page_link(alert, label="Alert", icon="🚨")

    # Robot Operations
    st.markdown(
        '<div class="sidebar-heading">Robot Operations</div>',
        unsafe_allow_html=True
    )

    st.page_link(robot, label="Robot Control", icon="🤖")
    st.page_link(obstacle, label="Obstacle Detection", icon="🎯")

    st.page_link(
    smart_navigation,
    label="AI Smart Navigation",
    icon="🧭"
)

    st.page_link(
    battery,
    label="Battery Monitoring",
    icon="🔋"

    )
    st.page_link(
    camera,
    label="Live Camera Monitoring",
    icon="📷"
)

    st.page_link(
    emergency,
    label="Emergency Notification",
    icon="🚨"
)

    st.page_link(
    location,
    label="Robot Location Tracking",
    icon="🧭"
)

    # AI Features
    st.markdown(
        '<div class="sidebar-heading">AI Features</div>',
        unsafe_allow_html=True
    )

    st.page_link(risk, label="AI Risk Prediction", icon="📊")
    st.page_link(anomaly, label="AI Anomaly Detection", icon="🔍")
    st.page_link(gas_prediction, label="AI Gas Prediction", icon="📈")
    
    st.page_link(
    toxic_gas,
    label="AI Toxic Gas Detection",
    icon="☣️"
)

    st.page_link(
    structural,
    label="AI Structural Damage",
    icon="🏗️"
)

    # Data Analytics
    st.markdown(
        '<div class="sidebar-heading">Data Analytics</div>',
        unsafe_allow_html=True
    )

    st.page_link(
        history,
        label="Sensor History",
        icon="📊"
    )
    st.page_link(
    trend,
    label="AI Sensor Trend Analysis",
    icon="📈"
)

    st.page_link(
    dashboard,
    label="Real-Time Sensor Dashboard",
    icon="📊"
)

    st.page_link(
    maintenance,
    label="AI Predictive Maintenance",
    icon="🔧"
)

    st.page_link(
    report,
    label="Daily & Weekly Report",
    icon="📅"
)

    st.markdown("---")

    st.markdown(
        f"👤 **{st.session_state.username}**"
    )

    st.success("🟢 System Online")

    if st.button("🚪 Logout", use_container_width=True):

        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()


# ---------------- RUN SELECTED PAGE ----------------
navigation.run()
