
import streamlit as st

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

/* Main background */
.stApp {
    background: #f4f7fc;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101d38, #172d50);
}

section[data-testid="stSidebar"] * {
    color: white;
}

/* Sidebar navigation */
section[data-testid="stSidebar"] [data-testid="stSidebarNav"] {
    padding-top: 15px;
}

section[data-testid="stSidebar"] [aria-current="page"] {
    background: #1677e8;
    border-radius: 10px;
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
    width: 100%;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background: #0955bd;
    color: white;
}

/* Login card */
.login-card {
    background: white;
    padding: 35px;
    border-radius: 18px;
    box-shadow: 0 5px 25px rgba(20, 50, 90, 0.10);
    min-height: 430px;
}

/* Hero section */
.hero {
    background: linear-gradient(135deg, #10264a, #087eaa);
    color: white;
    padding: 45px 25px;
    border-radius: 18px;
    min-height: 430px;
    text-align: center;
}

.hero h1 {
    color: white;
    font-size: 34px;
}

.hero p {
    color: #e0f2fe;
    font-size: 17px;
}

/* Feature cards */
.feature-card {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #e1eaf5;
    box-shadow: 0 3px 12px rgba(20, 50, 90, 0.06);
    min-height: 130px;
}

.feature-card h3 {
    font-size: 19px;
    margin-bottom: 8px;
}

.feature-card p {
    color: #52647c;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)

/* Sidebar category headings */
section[data-testid="stSidebar"] [data-testid="stSidebarNavSectionHeader"] {
    font-size: 12px !important;
    font-weight: 600 !important;
    padding-top: 8px !important;
    padding-bottom: 4px !important;
    margin-bottom: 2px !important;
}

/* Sidebar subtopic spacing */
section[data-testid="stSidebar"] [data-testid="stSidebarNavLink"] {
    font-size: 14px !important;
    padding-top: 5px !important;
    padding-bottom: 5px !important;
}



# ---------------- LOGIN PAGE ----------------
def login_page():

    st.markdown("<br>", unsafe_allow_html=True)

    left, right = st.columns([1, 1.1], gap="large")

    with left:
        st.markdown("""
        <div class="hero">
            <div style="font-size:100px;">🤖</div>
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
                "🔑 Login"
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


# ---------------- HOME DASHBOARD ----------------
def home_page():

    st.markdown("""
    <h1>🏠 Underground Monitoring Dashboard</h1>
    <p style="color:#64748b;font-size:17px;">
        Welcome to the Underground Environmental Monitoring System
    </p>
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
                <div style="font-size:35px;">{card[0]}</div>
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

    st.markdown("""
    ### 📌 Project Modules

    - Environmental Monitoring
    - Robot Control Simulation
    - Obstacle Detection Simulation
    - AI-Based Risk Prediction
    - AI-Based Anomaly Detection
    - AI-Based Gas Prediction
    """)


# ---------------- NAVIGATION ----------------
pages = {

    "Home": [
        st.Page(
            home_page,
            title="Home",
            icon="🏠",
            default=True
        )
    ],

    "Environmental Monitoring": [
        st.Page(
            "pages/1_Temperature.py",
            title="Temperature",
            icon="🌡️"
        ),
        st.Page(
            "pages/2_Humidity.py",
            title="Humidity",
            icon="💧"
        ),
        st.Page(
            "pages/3_Gas.py",
            title="Gas",
            icon="🔥"
        ),
        st.Page(
            "pages/4_Alert.py",
            title="Alert",
            icon="🚨"
        )
    ],

    "Robot Operations": [
        st.Page(
            "pages/5_Robot_Control.py",
            title="Robot Control",
            icon="🤖"
        ),
        st.Page(
            "pages/6_Obstacle_Detection.py",
            title="Obstacle Detection",
            icon="🎯"
        )
    ],

    "AI Features": [
        st.Page(
            "pages/7_AI_Risk_Prediction.py",
            title="AI Risk Prediction",
            icon="📊"
        ),
        st.Page(
            "pages/8_AI_Anomaly_Detection.py",
            title="AI Anomaly Detection",
            icon="🔍"
        ),
        st.Page(
            "pages/9_AI_Gas_Prediction.py",
            title="AI Gas Prediction",
            icon="📈"
        )
    ]
}


# ---------------- START NAVIGATION ----------------
navigation = st.navigation(pages, position="sidebar")


# ---------------- SIDEBAR BRANDING ----------------
st.sidebar.markdown("""
<div style="text-align:center;padding:15px 5px 25px;">
    <div style="font-size:65px;">🤖</div>
    <h2 style="color:white;font-size:21px;">
        Underground<br>
        Monitoring <span style="color:#20c9ef;">Robot</span>
    </h2>
    <p style="color:#a9c5e8;font-size:12px;">
        SMART MONITORING SYSTEM
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------- LOGIN CHECK ----------------
if not st.session_state.logged_in:

    login_page()
    st.stop()


# ---------------- LOGGED-IN SIDEBAR ----------------
st.sidebar.markdown("---")

st.sidebar.markdown(
    f"👤 **{st.session_state.username}**"
)

st.sidebar.success("🟢 System Online")

if st.sidebar.button("🚪 Logout", use_container_width=True):

    st.session_state.logged_in = False
    st.session_state.username = ""
    st.rerun()


# ---------------- RUN SELECTED PAGE ----------------
navigation.run()
