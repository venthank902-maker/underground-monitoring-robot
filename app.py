import streamlit as st
from supabase import create_client

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Underground Monitoring Robot",
    page_icon="R",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------- SUPABASE CONNECTION ----------------
@st.cache_resource
def get_supabase():
    return create_client(
        st.secrets["SUPABASE_URL"],
        st.secrets["SUPABASE_KEY"],  # Use the publishable/anon key, never service_role here.
    )

try:
    supabase = get_supabase()
except Exception:
    st.error(
        "Supabase connection settings are missing. Add SUPABASE_URL and "
        "SUPABASE_KEY in Streamlit Secrets, then restart the app."
    )
    st.stop()

# ---------------- SESSION STATE ----------------
defaults = {
    "logged_in": False,
    "username": "",
    "user_id": "",
    "user_role": "user",
    "auth_access_token": "",
    "auth_refresh_token": "",
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------------- STYLING ----------------
st.markdown("""
<style>
.stApp { background: #f4f7fc; }
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101d38, #172d50);
}
section[data-testid="stSidebar"] p { color: #d7e6fa; }
h1, h2, h3 { color: #123d70; }
.stTextInput input { border-radius: 10px; }
.stButton button, .stLinkButton a {
    border-radius: 10px;
    font-weight: 600;
}
.login-hero {
    background: linear-gradient(135deg, #10264a, #087eaa);
    color: white;
    padding: 42px 25px;
    border-radius: 18px;
    min-height: 390px;
    text-align: center;
}
.login-hero h1 { color: white; }
.login-hero p { color: #e0f2fe; }
.login-card {
    background: white;
    padding: 28px;
    border-radius: 18px;
    box-shadow: 0 5px 25px rgba(20,50,90,.10);
}
.feature-card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #e1eaf5;
    min-height: 130px;
}
.feature-card p { color: #52647c; font-size: 13px; }
</style>
""", unsafe_allow_html=True)

# ---------------- AUTH HELPERS ----------------
def set_user_session(user):
    """Allow any successfully authenticated Supabase user into the dashboard.

    A profiles row and admin approval are optional. This lets ordinary users
    sign in without the project owner manually creating/approving a profile.
    """
    metadata = getattr(user, "user_metadata", None) or {}
    app_metadata = getattr(user, "app_metadata", None) or {}

    email = getattr(user, "email", None) or ""
    display_name = (
        metadata.get("full_name")
        or metadata.get("name")
        or metadata.get("display_name")
        or email
        or "User"
    )

    # Read a profile if one exists, but do not block login if it does not.
    role = app_metadata.get("role") or "user"
    try:
        profile_result = (
            supabase.table("profiles")
            .select("id,email,full_name,role,approved")
            .eq("id", user.id)
            .execute()
        )
        if profile_result.data:
            profile = profile_result.data[0]
            display_name = profile.get("full_name") or profile.get("email") or display_name
            role = profile.get("role") or role
    except Exception:
        # The profiles table is optional for standard user login.
        pass

    st.session_state.logged_in = True
    st.session_state.username = display_name
    st.session_state.user_id = user.id
    st.session_state.user_role = role
    return True


def handle_oauth_callback():
    """Exchange the OAuth authorization code returned to the Streamlit URL."""
    code = st.query_params.get("code")
    if not code:
        return

    try:
        auth_response = supabase.auth.exchange_code_for_session(code)
        user = auth_response.user
        session = auth_response.session
        if user and session:
            st.session_state.auth_access_token = session.access_token
            st.session_state.auth_refresh_token = session.refresh_token
            if set_user_session(user):
                st.query_params.clear()
                st.rerun()
        else:
            st.error("Google sign-in did not return a valid session.")
    except Exception:
        st.error(
            "Google sign-in could not be completed. Check the Supabase Google "
            "provider and redirect URL settings, then try again."
        )
    finally:
        # Remove the one-time code from the browser URL after processing.
        if "code" in st.query_params:
            st.query_params.clear()


# Process OAuth return before deciding whether to show the login screen.
handle_oauth_callback()

# ---------------- HOME PAGE ----------------
def home_page():
    st.markdown(
        "<h1>Underground Monitoring Dashboard</h1>"
        "<p style='color:#64748b;font-size:16px;'>Welcome to the Underground "
        "Environmental Monitoring System</p>",
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""
        <div style="background:linear-gradient(100deg,#123d70,#087eaa);
        padding:28px;border-radius:16px;color:white;margin-bottom:22px;">
          <h2 style="color:white;">Welcome, {st.session_state.username}!</h2>
          <p style="color:#e0f2fe;">Monitor simulated underground conditions,
          explore robot operations and review AI-style analysis.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    columns = st.columns(4)
    cards = [
        ("1", "Environmental Monitoring", "Temperature, humidity and gas"),
        ("2", "Smart Alerts", "Simulated warning conditions"),
        ("3", "Robot Operations", "Robot movement simulation"),
        ("4", "AI Analysis", "Risk and anomaly demonstrations"),
    ]
    for col, card in zip(columns, cards):
        with col:
            st.markdown(
                f"<div class='feature-card'><div style='font-size:30px'>{card[0]}"
                f"</div><h3>{card[1]}</h3><p>{card[2]}</p></div>",
                unsafe_allow_html=True,
            )
    st.info(
        "Demo simulation only: this project uses simulated data and does not "
        "connect to physical sensors or control a real robot."
    )


# ---------------- LOGIN PAGE ----------------
def login_page():
    left, right = st.columns([1, 1.05], gap="large")

    with left:
        st.markdown(
            """
            <div class="login-hero">
              <div style="font-size:28px;font-weight:700;">ROBOT</div>
              <h1>Underground<br>Monitoring Robot</h1>
              <h3 style="color:#38d9ff;">Monitor | Analyze | Stay Safe</h3>
              <hr style="border-color:#5a789c;">
              <p>A software-based underground environmental monitoring
              and robotic control simulation.</p>
              <div style="font-size:20px;">TEMPERATURE | HUMIDITY | GAS | ALERTS</div>
              <p>Smart Monitoring | AI Analysis | Robot Simulation</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with right:
        st.markdown("<div class='login-card'>", unsafe_allow_html=True)
        st.markdown("<h1 style='text-align:center;'>Welcome Back</h1>",
                    unsafe_allow_html=True)
        st.markdown(
            "<p style='text-align:center;color:#64748b;'>Login to access "
            "the monitoring dashboard</p>",
            unsafe_allow_html=True,
        )

        # Google OAuth: Supabase returns a URL; user completes sign-in there.
        try:
            oauth = supabase.auth.sign_in_with_oauth({
                "provider": "google",
                "options": {
                    "redirect_to": st.secrets["APP_URL"],
                },
            })
            google_url = oauth.url
            st.link_button(
                "Continue with Google",
                google_url,
                use_container_width=True,
            )
        except Exception:
            st.warning(
                "Google Login is not configured yet. Enable Google under "
                "Supabase Authentication > Sign In / Providers and set APP_URL "
                "in Streamlit Secrets."
            )

        st.markdown(
            "<div style='text-align:center;color:#94a3b8;margin:14px 0;'>"
            "OR LOGIN WITH EMAIL</div>",
            unsafe_allow_html=True,
        )

        with st.form("login_form"):
            email = st.text_input("Email address", placeholder="Enter your email")
            password = st.text_input(
                "Password", type="password", placeholder="Enter your password"
            )
            submitted = st.form_submit_button("Login", use_container_width=True)

        if submitted:
            if not email or not password:
                st.warning("Please enter your email and password.")
            else:
                try:
                    result = supabase.auth.sign_in_with_password({
                        "email": email,
                        "password": password,
                    })
                    if result.user and set_user_session(result.user):
                        if result.session:
                            st.session_state.auth_access_token = result.session.access_token
                            st.session_state.auth_refresh_token = result.session.refresh_token
                        st.success("Login successful!")
                        st.rerun()
                except Exception:
                    st.error("Login failed. Check your email and password.")

        st.markdown(
            "<p style='text-align:center;color:#64748b;font-size:12px;'>"
            "Underground Monitoring Robot Project</p>",
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)


# ---------------- ADMIN DASHBOARD ----------------
def admin_page():
    st.title("Admin Dashboard")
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
            return

        pending = [
            user for user in users
            if not user.get("approved", False) and user.get("role") != "admin"
        ]
        c1, c2 = st.columns(2)
        c1.metric("Total Registered Users", len(users))
        c2.metric("Pending Approvals", len(pending))

        st.subheader("Registered Users")
        for user in users:
            with st.container(border=True):
                col1, col2, col3 = st.columns([3, 2, 2])
                with col1:
                    st.write("**Name:**", user.get("full_name") or "N/A")
                    st.write("**Email:**", user.get("email") or "N/A")
                with col2:
                    st.write("**Role:**", user.get("role") or "user")
                    if user.get("approved", False):
                        st.success("Approved")
                    else:
                        st.warning("Pending Approval")
                with col3:
                    if (
                        not user.get("approved", False)
                        and user.get("role") != "admin"
                    ):
                        if st.button(
                            "Approve User", key=f"approve_{user['id']}"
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
        st.error("Unable to load users. Check the profiles table permissions.")


# ---------------- LOGIN GATE ----------------
if not st.session_state.logged_in:
    login_page()
    st.stop()

# ---------------- PAGES (ONLY AFTER LOGIN) ----------------
home = st.Page(home_page, title="Home", default=True)
temperature = st.Page("pages/1_Temperature.py", title="Temperature")
humidity = st.Page("pages/2_Humidity.py", title="Humidity")
gas = st.Page("pages/3_Gas.py", title="Gas")
alert = st.Page("pages/4_Alert.py", title="Alert")
robot = st.Page("pages/5_Robot_Control.py", title="Robot Control")
obstacle = st.Page("pages/6_Obstacle_Detection.py", title="Obstacle Detection")
risk = st.Page("pages/7_AI_Risk_Prediction.py", title="AI Risk Prediction")
anomaly = st.Page("pages/8_AI_Anomaly_Detection.py", title="AI Anomaly Detection")
gas_prediction = st.Page("pages/9_AI_Gas_Prediction.py", title="AI Gas Prediction")
history = st.Page("pages/10_Sensor_History.py", title="Sensor History")
trend = st.Page("pages/11_AI_Sensor_Trend_Analysis.py", title="AI Sensor Trend Analysis")
smart_navigation = st.Page("pages/12_AI_Smart_Navigation.py", title="AI Smart Navigation")
admin = st.Page(admin_page, title="Admin Dashboard")

page_list = [
    home, temperature, humidity, gas, alert, robot, obstacle,
    risk, anomaly, gas_prediction, history, trend, smart_navigation,
]
if st.session_state.user_role == "admin":
    page_list.append(admin)

navigation = st.navigation(page_list, position="hidden")

# ---------------- SIDEBAR (ONLY AFTER LOGIN) ----------------
with st.sidebar:
    st.markdown(
        """
        <div style="text-align:center;padding:10px 5px 20px;">
          <div style="font-size:24px;font-weight:700;color:white;">ROBOT</div>
          <h2 style="color:white;font-size:20px;">Underground<br>
          Monitoring <span style="color:#20c9ef;">Robot</span></h2>
          <p style="font-size:11px;">SMART MONITORING SYSTEM</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.page_link(home, label="Home", )
    st.caption("ENVIRONMENTAL MONITORING")
    st.page_link(temperature, label="Temperature", )
    st.page_link(humidity, label="Humidity", )
    st.page_link(gas, label="Gas", )
    st.page_link(alert, label="Alert", )
    st.caption("ROBOT OPERATIONS")
    st.page_link(robot, label="Robot Control", )
    st.page_link(obstacle, label="Obstacle Detection", )
    st.page_link(smart_navigation, label="AI Smart Navigation", )
    st.caption("AI FEATURES")
    st.page_link(risk, label="AI Risk Prediction", )
    st.page_link(anomaly, label="AI Anomaly Detection", )
    st.page_link(gas_prediction, label="AI Gas Prediction", )
    st.caption("DATA ANALYTICS")
    st.page_link(history, label="Sensor History", )
    st.page_link(trend, label="AI Sensor Trend Analysis", )
    if st.session_state.user_role == "admin":
        st.caption("ADMINISTRATION")
        st.page_link(admin, label="Admin Dashboard", )

    st.divider()
    st.write(f"**{st.session_state.username}**")
    st.success("System Online")
    if st.button("Logout", use_container_width=True):
        try:
            supabase.auth.sign_out()
        except Exception:
            pass
        for key, value in defaults.items():
            st.session_state[key] = value
        st.rerun()

navigation.run()
