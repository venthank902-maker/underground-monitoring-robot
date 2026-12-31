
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

section[data-testid="stSidebar"] h2 {
    color: #ffffff !important;
}

section[data-testid="stSidebar"] h2 span {
    color: #20c9ef !important;
}

section[data-testid="stSidebar"] p {
    color: #a9c5e8 !important;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101d38, #172d50);
}

section[data-testid="stSidebar"]
[data-testid="stMarkdownContainer"] p {
    color: white !important;
}

section[data-testid="stSidebar"] [data-testid="stAlert"] {
    background: #dcfce7 !important;
    border: 1px solid #86efac !important;
    border-radius: 10px !important;
}

section[data-testid="stSidebar"] [data-testid="stAlert"] p {
    color: #166534 !important;
    font-weight: 600 !important;
}

/* Make Material icons in sidebar navigation clearly visible */
section[data-testid="stSidebar"] [data-testid="stPageLink"] svg {
    color: #20c9ef !important;
    fill: #20c9ef !important;
    width: 1.25rem !important;
    height: 1.25rem !important;
}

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

h1, h2, h3 {
    color: #123d70;
}

.stTextInput input {
    border-radius: 10px;
    border: 1px solid #cbd5e1;
    padding: 12px;
}

.stButton button,
.stFormSubmitButton button {
    background: linear-gradient(90deg, #1269e8, #08a5d8);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 22px;
    font-weight: bold;
}

.login-card {
    background: white;
    padding: 30px;
    border-radius: 18px;
    box-shadow: 0 5px 25px rgba(20, 50, 90, 0.10);
}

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
    <div class="robot-area">
        <div class="robot">
            <div class="antenna"></div>
            <div class="robot-head">
                <span class="eye"></span>
                <span class="eye"></span>
                <div class="mouth"></div>
            </div>
            <div class="robot-body">
                <div class="light-row">
                    <span></span><span></span><span></span>
                </div>
                <div class="screen">AI</div>
                <div class="body-light"></div>
            </div>
            <div class="arm left-arm"></div>
            <div class="arm right-arm"></div>
            <div class="leg left-leg"></div>
            <div class="leg right-leg"></div>
        </div>
        <h3>UNDERGROUND ROBOT ACTIVE</h3>
        <p>AI Environmental Monitoring System</p>
    </div>

    <style>
    .robot-area {
        text-align:center;
        padding:30px;
        background:linear-gradient(135deg,#071b35,#123d70);
        border-radius:20px;
        color:white;
    }
    .robot {
        position:relative;
        width:150px;
        height:220px;
        margin:20px auto;
        animation:robotmove 2s infinite ease-in-out;
    }
    .antenna {
        width:5px;
        height:22px;
        background:#00eaff;
        margin:auto;
        position:relative;
    }
    .antenna:before {
        content:"";
        position:absolute;
        top:-9px;
        left:-5px;
        width:15px;
        height:15px;
        border-radius:50%;
        background:#00eaff;
        box-shadow:0 0 15px #00eaff;
        animation:blink .7s infinite alternate;
    }
    .robot-head {
        width:85px;
        height:55px;
        margin:auto;
        background:#b9d7e8;
        border:4px solid #00d9ff;
        border-radius:15px;
        display:flex;
        justify-content:center;
        align-items:center;
        gap:15px;
        position:relative;
    }
    .eye {
        width:12px;
        height:12px;
        border-radius:50%;
        background:#00eaff;
        box-shadow:0 0 12px #00eaff;
        animation:blink .6s infinite alternate;
    }
    .mouth {
        position:absolute;
        bottom:7px;
        width:22px;
        height:4px;
        background:#123d70;
        border-radius:5px;
    }
    .robot-body {
        width:90px;
        height:85px;
        margin:5px auto;
        background:linear-gradient(145deg,#d9e9f2,#648ba7);
        border:4px solid #00d9ff;
        border-radius:14px;
        position:relative;
        box-shadow:0 0 18px #00d9ff;
    }
    .light-row {
        display:flex;
        justify-content:center;
        gap:9px;
        padding-top:10px;
    }
    .light-row span {
        width:9px;
        height:9px;
        border-radius:50%;
        background:#00ff88;
        box-shadow:0 0 12px #00ff88;
        animation:blink .5s infinite alternate;
    }
    .screen {
        margin:8px auto;
        width:38px;
        padding:4px;
        background:#082b45;
        color:#00ffcc;
        border-radius:5px;
        font-weight:bold;
    }
    .body-light {
        width:8px;
        height:8px;
        margin:auto;
        border-radius:50%;
        background:#ffdf00;
        box-shadow:0 0 12px #ffdf00;
        animation:blink .4s infinite alternate;
    }
    .arm {
        position:absolute;
        top:82px;
        width:17px;
        height:65px;
        background:#91b5ca;
        border:3px solid #00d9ff;
        border-radius:12px;
    }
    .left-arm { left:5px; transform:rotate(15deg); }
    .right-arm { right:5px; transform:rotate(-15deg); }
    .leg {
        position:absolute;
        top:150px;
        width:22px;
        height:55px;
        background:#91b5ca;
        border:3px solid #00d9ff;
        border-radius:10px;
    }
    .left-leg { left:45px; }
    .right-leg { right:45px; }
    @keyframes blink {
        from { opacity:.3; }
        to { opacity:1; }
    }
    @keyframes robotmove {
        0%,100% { transform:translateY(0); }
        50% { transform:translateY(-10px); }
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
    icon="☁️"
)

alert = st.Page(
    "pages/4_Alert.py",
    title="Alert",
    icon="🚨"
)

robot = st.Page(
    "pages/5_Robot_Control.py",
    title="Robot Control",
    icon=":material/smart_toy:"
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

# ---------------- DEVELOPER TEAM PAGE ----------------
developer = st.Page(
    "pages/22_Developer_Team.py",
    title="Developer Team",
    icon="👩‍💻"
)

help_guide = st.Page(
    "pages/23_Help_User_Guide.py",
    title="Help & User Guide",
    icon="❓"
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
        report,
        developer,
        help_guide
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
        <div style="
            width:82px;
            height:82px;
            margin:0 auto 12px;
            border-radius:50%;
            display:flex;
            align-items:center;
            justify-content:center;
            background:radial-gradient(circle,#164c70 0%,#0b2342 72%);
            border:2px solid #20c9ef;
            box-shadow:0 0 18px rgba(32,201,239,.65), inset 0 0 12px rgba(32,201,239,.25);
        ">
            <svg width="55" height="55" viewBox="0 0 64 64" fill="none"
                 xmlns="http://www.w3.org/2000/svg" aria-label="Robot logo">
                <path d="M32 8V14" stroke="#20e5ff" stroke-width="3" stroke-linecap="round"/>
                <circle cx="32" cy="6" r="3" fill="#20e5ff"/>
                <rect x="10" y="16" width="44" height="34" rx="10"
                      fill="#153e60" stroke="#20e5ff" stroke-width="3"/>
                <rect x="16" y="23" width="32" height="17" rx="5"
                      fill="#071b35" stroke="#65eaff" stroke-width="2"/>
                <circle cx="24" cy="31.5" r="4" fill="#20e5ff"/>
                <circle cx="40" cy="31.5" r="4" fill="#20e5ff"/>
                <path d="M25 44H39" stroke="#20e5ff" stroke-width="3" stroke-linecap="round"/>
                <path d="M5 27V39M59 27V39" stroke="#20e5ff" stroke-width="4" stroke-linecap="round"/>
                <path d="M22 53V57M42 53V57" stroke="#20e5ff" stroke-width="4" stroke-linecap="round"/>
            </svg>
        </div>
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
    st.page_link(gas, label="Gas", icon="☁️")
    st.page_link(alert, label="Alert", icon="🚨")

    # Robot Operations
    st.markdown(
        '<div class="sidebar-heading">Robot Operations</div>',
        unsafe_allow_html=True
    )

    st.page_link(robot, label="Robot Control", icon=":material/smart_toy:")
    st.page_link(obstacle, label="Obstacle Detection", icon="🎯")
    st.page_link(battery, label="Battery Monitoring", icon="🔋")
    st.page_link(camera, label="Live Camera Monitoring", icon="📷")
    st.page_link(emergency, label="Emergency Notification", icon="🚨")
    st.page_link(location, label="Robot Location Tracking", icon="🧭")

    # AI Features
    st.markdown(
        '<div class="sidebar-heading">AI Features</div>',
        unsafe_allow_html=True
    )

    st.page_link(smart_navigation, label="AI Smart Navigation", icon="🧭")
    st.page_link(risk, label="AI Risk Prediction", icon="📊")
    st.page_link(anomaly, label="AI Anomaly Detection", icon="🔍")
    st.page_link(gas_prediction, label="AI Gas Prediction", icon="📈")
    st.page_link(toxic_gas, label="AI Toxic Gas Detection", icon="☣️")
    st.page_link(structural, label="AI Structural Damage", icon="🏗️")

    # Data Analytics
    st.markdown(
        '<div class="sidebar-heading">Data Analytics</div>',
        unsafe_allow_html=True
    )

    st.page_link(history, label="Sensor History", icon="📊")
    st.page_link(trend, label="AI Sensor Trend Analysis", icon="📈")
    st.page_link(dashboard, label="Real-Time Sensor Dashboard", icon="📊")
    st.page_link(maintenance, label="AI Predictive Maintenance", icon="🔧")
    st.page_link(report, label="Daily & Weekly Report", icon="📅")

    # Developer Team
    st.markdown("---")

    st.page_link(
        developer,
        label="Developer Team",
        icon="👩‍💻"
    )

    st.page_link(
    help_guide,
    label="Help & User Guide",
    icon="❓"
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
