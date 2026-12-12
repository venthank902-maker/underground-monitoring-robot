import streamlit as st

st.set_page_config(page_title="Underground Monitoring Robot")

# Login
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.title("🔐 Underground Robot Login")
    username = st.text_input("Enter Username")
    password = st.text_input("Enter Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "robot123":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Invalid Username or Password")
    st.stop()

# Home Page

def home():

    st.markdown("""
    <style>
    .main {
        background-color: #f4f7fc;
    }
    .hero {
        background: linear-gradient(120deg, #071a36, #123d70, #087e8b);
        padding: 40px;
        border-radius: 18px;
        color: white;
    }
    .hero h1 {
        color: white;
        font-size: 36px;
    }
    .hero p {
        color: #e0edf7;
        font-size: 17px;
    }
    .feature {
        background: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #dce5f0;
        min-height: 145px;
    }
    .feature h3 {
        color: #123d70;
    }
    .feature p {
        color: #52647a;
    }
    </style>
    """, unsafe_allow_html=True)

    # Welcome Banner
    st.markdown("""
    <div class="hero">
        <h1>🤖 UNDERGROUND MONITORING ROBOT</h1>
        <p>Smart Environmental Monitoring & Remote Robot Control System</p>
        <hr>
        <p>
        An intelligent Python-based system for underground
        environmental monitoring, safety alerts and robotic control.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.info("🧪 DEMO MODE | Simulated Sensor Data - No Real Hardware Connected")

    # Overview
    st.subheader("📊 System Overview")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="feature">
        <h3>🌡️ Temperature</h3>
        <p>Monitor underground temperature conditions.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="feature">
        <h3>💧 Humidity</h3>
        <p>Track environmental moisture levels.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="feature">
        <h3>🌫️ Gas Detection</h3>
        <p>Monitor gas levels and safety conditions.</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.subheader("⚙️ Robot Features")

    c4, c5, c6 = st.columns(3)

    with c4:
        st.markdown("""
        <div class="feature">
        <h3>🚨 Alert System</h3>
        <p>Generate warnings when readings exceed safety limits.</p>
        </div>
        """, unsafe_allow_html=True)

    with c5:
        st.markdown("""
        <div class="feature">
        <h3>🤖 Robot Control</h3>
        <p>Access the robot movement control interface.</p>
        </div>
        """, unsafe_allow_html=True)

    with c6:
        st.markdown("""
        <div class="feature">
        <h3>🚧 Obstacle Detection</h3>
        <p>Demonstrate obstacle detection through simulation.</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.subheader("🔄 Working Process")

    st.markdown("""
    **01. Environmental Monitoring**

    Collect temperature, humidity and gas readings.

    **02. Data Processing**

    Process environmental readings using Python.

    **03. Safety Analysis**

    Compare readings with configured safety thresholds.

    **04. Alert Generation**

    Display warnings when abnormal conditions are detected.

    **05. Robot Control**

    Access robot movement and obstacle detection modules.
    """)

    st.divider()

    st.subheader("👨‍💻 Project Development Team")

    team = ["Ajitha", "Devadharshini", "Indhumathi",
            "Kanimozhi", "Santhiya"]

    for i, member in enumerate(team, 1):
        st.write(f"**{i}. {member}**")

    st.divider()

    st.markdown("""
    <div style="text-align:center; color:gray;">
    <h4>UNDERGROUND MONITORING ROBOT</h4>
    Python | Streamlit | Environmental Monitoring
    <p>Academic Project Demonstration</p>
    </div>
    """, unsafe_allow_html=True)

# Logout
if st.sidebar.button("🚪 Logout"):
    st.session_state.logged_in = False
    st.rerun()


# Page Navigation
pages = {
    "Main": [
        st.Page(home, title="Home", icon="🏠", default=True)
    ],
    "Monitoring": [
        st.Page("pages/1_Temperature.py", title="Temperature", icon="🌡️"),
        st.Page("pages/2_Humidity.py", title="Humidity", icon="💧"),
        st.Page("pages/3_Gas.py", title="Gas", icon="🌫️"),
        st.Page("pages/4_Alert.py", title="Alert", icon="🚨"),
    ],
    "Robot": [
        st.Page("pages/5_Robot_Control.py", title="Robot Control", icon="🤖")
    ],
    "Features": [
        st.Page("pages/6_Obstacle_Detection.py", title="Obstacle Detection", icon="🚧")
    ],
    "AI Features": [
        st.Page("pages/7_AI_Risk_Prediction.py", title="AI Risk Prediction", icon="🧠"),
        st.Page("pages/8_AI_Anomaly_Detection.py", title="AI Anomaly Detection", icon="🔍")
        st.Page(
    "pages/9_AI_Gas_Prediction.py",
    title="AI Gas Prediction",
    icon="🌫️"
),
    ]
}

navigation = st.navigation(pages)
navigation.run()

