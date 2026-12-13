
import streamlit as st

st.set_page_config(
    page_title="Underground Monitoring Robot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- LOGIN ----------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged_in:

    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(135deg, #0b1730, #142b4d);
        }
        .login-title {
            text-align: center;
            color: white;
            font-size: 32px;
            font-weight: bold;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="login-title">🤖 Underground Monitoring Robot</div>',
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")

    col1, col2, col3 = st.columns([1, 1.2, 1])

    with col2:
        st.subheader("🔐 Admin Login")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login", use_container_width=True):

            if username == "admin" and password == "robot123":
                st.session_state.logged_in = True
                st.session_state.username = username
                st.rerun()
            else:
                st.error("Invalid Username or Password")

    st.stop()


# ---------------- MAIN CSS ----------------

st.markdown(
    """
    <style>

    /* Main background */
    .stApp {
        background-color: #f4f7fb;
    }

    /* Original Sidebar Background */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #101d38, #172d50);
    }

    /* Sidebar Text */
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span {
        color: white;
    }

    /* Sidebar Category Headings */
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

    /* Main heading */
    .main-title {
        color: #17365d;
        font-size: 30px;
        font-weight: bold;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ---------------- PAGE DEFINITIONS ----------------

home = st.Page(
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
    title="Gas Detection",
    icon="☁️"
)

alert = st.Page(
    "pages/4_Alert.py",
    title="Alert System",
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
    icon="🚧"
)

risk = st.Page(
    "pages/7_AI_Risk_Prediction.py",
    title="AI Risk Prediction",
    icon="🧠"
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


# ---------------- NAVIGATION ----------------

pg = st.navigation(
    [
        home,
        humidity,
        gas,
        alert,
        robot,
        obstacle,
        risk,
        anomaly,
        gas_prediction,
        history
    ],
    position="hidden"
)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown(
        """
        <h2 style="color:white; text-align:center;">
            🤖 UNDERGROUND ROBOT
        </h2>
        <p style="color:#9bb9df; text-align:center; font-size:12px;">
            Monitoring Dashboard
        </p>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown(
        '<div class="sidebar-heading">Environmental Monitoring</div>',
        unsafe_allow_html=True
    )

    st.page_link(home, label="Temperature", icon="🌡️")
    st.page_link(humidity, label="Humidity", icon="💧")
    st.page_link(gas, label="Gas Detection", icon="☁️")
    st.page_link(alert, label="Alert System", icon="🚨")

    st.markdown(
        '<div class="sidebar-heading">Robot Operations</div>',
        unsafe_allow_html=True
    )

    st.page_link(robot, label="Robot Control", icon="🤖")
    st.page_link(obstacle, label="Obstacle Detection", icon="🚧")

    st.markdown(
        '<div class="sidebar-heading">Artificial Intelligence</div>',
        unsafe_allow_html=True
    )

    st.page_link(risk, label="AI Risk Prediction", icon="🧠")
    st.page_link(anomaly, label="AI Anomaly Detection", icon="🔍")
    st.page_link(
        gas_prediction,
        label="AI Gas Prediction",
        icon="📈"
    )

    st.markdown(
        '<div class="sidebar-heading">Data Analytics</div>',
        unsafe_allow_html=True
    )

    st.page_link(
        history,
        label="Sensor History",
        icon="📊"
    )

    st.divider()

    st.markdown(
        f"👤 **{st.session_state.username}**"
    )

    st.success("🟢 System Online")

    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()


# ---------------- RUN SELECTED PAGE ----------------

pg.run()
