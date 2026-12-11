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
    st.title("🤖 Underground Monitoring Robot")
    st.subheader("Home Dashboard")
    st.info("Demo Simulation - Not real sensor data")

    st.write("Welcome to our project!")
    st.write("Select a page from the left menu.")

    st.subheader("Project Features")
    st.write("""
    - Temperature Monitoring
    - Humidity Monitoring
    - Gas Monitoring
    - Alert System
    - Robot Control
    """)

    st.subheader("Our Team")
    st.write("""
    1. Ajitha
    2. Devadharshini
    3. Indhumathi
    4. Kanimozhi
    5. Santhiya
    """)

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
    ]
}

navigation = st.navigation(pages)
navigation.run()
