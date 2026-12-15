import streamlit as st
from supabase import create_client, Client

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Underground Monitoring Robot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- SUPABASE CONNECTION ----------------
if "supabase_client" not in st.session_state:
    st.session_state.supabase_client = create_client(
        st.secrets["SUPABASE_URL"],
        st.secrets["SUPABASE_KEY"]
    )

supabase = st.session_state.supabase_client

try:
    supabase = get_supabase()
except Exception as e:
    st.error("Supabase connection failed. Check Streamlit Secrets.")
    st.stop()
# ---------------- SESSION STATE ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "user_id" not in st.session_state:
    st.session_state.user_id = ""

if "user_role" not in st.session_state:
    st.session_state.user_role = "user"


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

    for column, card in zip([col1, col2, col3, col4], cards):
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


# ---------------- LOGIN AND SIGNUP PAGE ----------------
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
            <h1 style="text-align:center;">🔐 Welcome</h1>
            <p style="text-align:center;color:#64748b;">
                Access the monitoring system
            </p>
        </div>
        """, unsafe_allow_html=True)

        login_tab, signup_tab = st.tabs(["Login", "Sign Up"])

        # -------- LOGIN --------
        with login_tab:

            with st.form("login_form"):

                email = st.text_input(
                    "Email",
                    placeholder="Enter your email"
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

                if not email or not password:
                    st.warning("Please enter email and password.")

                else:
                    try:
                        result = supabase.auth.sign_in_with_password({
                            "email": email,
                            "password": password
                        })

                        user = result.user

                        if user is None:
                            st.error("Login failed.")

                        else:
                            profile_result = (
                                supabase.table("profiles")
                                .select("*")
                                .eq("id", user.id)
                                .execute()
                            )

                            if not profile_result.data:
                                supabase.auth.sign_out()
                                st.error("User profile not found.")

                            else:
                                profile = profile_result.data[0]

                                if not profile["approved"]:
                                    supabase.auth.sign_out()
                                    st.warning(
                                        "Your account is waiting for Admin approval."
                                    )
                                else:
                                    st.session_state.logged_in = True
                                    st.session_state.username = (
                                        profile["full_name"] or profile["email"]
                                    )
                                    st.session_state.user_id = user.id
                                    st.session_state.user_role = profile["role"]

                                    st.success("Login successful!")
                                    st.rerun()

                    except Exception as e:
                        st.error("Login Error")
                        st.code(str(e))

           
            

                   
        # -------- SIGN UP --------
        with signup_tab:

            with st.form("signup_form"):

                full_name = st.text_input(
                    "Full Name",
                    placeholder="Enter your name"
                )

                new_email = st.text_input(
                    "Email",
                    placeholder="Enter your email"
                )

                new_password = st.text_input(
                    "Create Password",
                    type="password"
                )

                confirm_password = st.text_input(
                    "Confirm Password",
                    type="password"
                )

                signup_button = st.form_submit_button(
                    "📝 Create Account",
                    use_container_width=True
                )

            if signup_button:

                if not full_name or not new_email or not new_password:
                    st.warning("Please fill all fields.")

                elif new_password != confirm_password:
                    st.error("Passwords do not match.")

                elif len(new_password) < 8:
                    st.warning(
                        "Password must contain at least 8 characters."
                    )

                else:
                    try:
                        result = supabase.auth.sign_up({
                            "email": new_email,
                            "password": new_password,
                            "options": {
                                "data": {
                                    "full_name": full_name
                                }
                            }
                        })

                        if result.user:
                            st.success(
                                "Registration successful! "
                                "Please verify your email if requested. "
                                "Your account will be available after "
                                "Admin approval."
                            )
                        else:
                            st.error("Registration could not be completed.")

                    except Exception:
                        st.error(
                            "Registration failed. "
                            "Check the email or try another email address."
                        )

        st.markdown("""
        <p style="text-align:center;color:#64748b;">
            Underground Monitoring Robot Project
        </p>
        """, unsafe_allow_html=True)


# ---------------- ADMIN DASHBOARD ----------------
def admin_page():

    st.title("🛡️ Admin Dashboard")
    st.write("Manage registered users and approve their accounts.")

    try:
        result = (
            supabase.table("profiles")
            .select("*")
            .order("created_at", desc=True)
            .execute()
        )

        users = result.data or []

        if not users:
            st.info("No registered users found.")

        else:
            pending = [
                u for u in users
                if not u["approved"] and u["role"] != "admin"
            ]

            st.metric("Total Registered Users", len(users))
            st.metric("Pending Approvals", len(pending))

            st.subheader("👥 Registered Users")

            for user in users:

                with st.container(border=True):

                    col1, col2, col3 = st.columns([3, 2, 2])

                    with col1:
                        st.write("**Name:**", user["full_name"] or "N/A")
                        st.write("**Email:**", user["email"])

                    with col2:
                        st.write("**Role:**", user["role"])

                        if user["approved"]:
                            st.success("Approved")
                        else:
                            st.warning("Pending Approval")

                    with col3:
                        if (
                            not user["approved"]
                            and user["role"] != "admin"
                        ):
                            if st.button(
                                "✅ Approve User",
                                key=f"approve_{user['id']}"
                            ):
                                (
                                    supabase.table("profiles")
                                    .update({"approved": True})
                                    .eq("id", user["id"])
                                    .execute()
                                )

                                st.success("User approved!")
                                st.rerun()

    except Exception:
        st.error("Unable to load users. Check Admin permissions.")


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

admin = st.Page(
    admin_page,
    title="Admin Dashboard",
    icon="🛡️"
)
# ---------------- HIDE SIDEBAR BEFORE LOGIN ----------------
if not st.session_state.logged_in:
    st.markdown("""
        <style>
        section[data-testid="stSidebar"] {
            display: none !important;
        }
        </style>
    """, unsafe_allow_html=True)


# ---------------- LOGIN CHECK ----------------
if not st.session_state.logged_in:
    login_page()
    st.stop()


# ---------------- NAVIGATION ----------------
page_list = [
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
    smart_navigation
]

if st.session_state.user_role == "admin":
    page_list.append(admin)

navigation = st.navigation(
    page_list,
    position="hidden"
)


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

    st.page_link(home, label="Home", icon="🏠")

    st.markdown(
        '<div class="sidebar-heading">Environmental Monitoring</div>',
        unsafe_allow_html=True
    )

    st.page_link(temperature, label="Temperature", icon="🌡️")
    st.page_link(humidity, label="Humidity", icon="💧")
    st.page_link(gas, label="Gas", icon="🔥")
    st.page_link(alert, label="Alert", icon="🚨")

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

    st.markdown(
        '<div class="sidebar-heading">AI Features</div>',
        unsafe_allow_html=True
    )

    st.page_link(risk, label="AI Risk Prediction", icon="📊")
    st.page_link(anomaly, label="AI Anomaly Detection", icon="🔍")
    st.page_link(gas_prediction, label="AI Gas Prediction", icon="📈")

    st.markdown(
        '<div class="sidebar-heading">Data Analytics</div>',
        unsafe_allow_html=True
    )

    st.page_link(history, label="Sensor History", icon="📊")
    st.page_link(trend, label="AI Sensor Trend Analysis", icon="📈")

    if st.session_state.user_role == "admin":
        st.markdown(
            '<div class="sidebar-heading">Administration</div>',
            unsafe_allow_html=True
        )
        st.page_link(admin, label="Admin Dashboard", icon="🛡️")

    st.markdown("---")

    st.markdown(f"👤 **{st.session_state.username}**")

    st.success("🟢 System Online")

    if st.button("🚪 Logout", use_container_width=True):
        try:
            supabase.auth.sign_out()
        except Exception:
            pass

        st.session_state.logged_in = False
        st.session_state.username = ""
        st.session_state.user_id = ""
        st.session_state.user_role = "user"

        st.rerun()


# ---------------- RUN SELECTED PAGE ----------------
navigation.run()
