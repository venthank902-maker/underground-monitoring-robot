
import streamlit as st
import pandas as pd
from datetime import datetime
from zoneinfo import ZoneInfo

st.set_page_config(
    page_title="Admin Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Admin Dashboard")
st.caption("Underground Monitoring Robot - System Overview")

# Admin access check
if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.stop()

if st.session_state.get("user_role") != "admin":
    st.error("Access Denied! Admin only.")
    st.stop()

# Current time
now = datetime.now(
    ZoneInfo("Asia/Kolkata")
)

st.info(
    "Dashboard Updated: "
    + now.strftime("%d-%m-%Y | %I:%M:%S %p IST")
)

# Supabase connection
from supabase import create_client

@st.cache_resource
def get_supabase():
    return create_client(
        st.secrets["SUPABASE_URL"],
        st.secrets["SUPABASE_KEY"]
    )

supabase = get_supabase()

try:
    result = (
        supabase.table("profiles")
        .select("*")
        .execute()
    )

    users = result.data or []

    total_users = len(users)
    approved_users = sum(
        1 for u in users if u.get("approved")
    )
    pending_users = sum(
        1 for u in users if not u.get("approved")
    )
    admin_users = sum(
        1 for u in users if u.get("role") == "admin"
    )

    st.subheader("👥 User Statistics")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Users", total_users)
    c2.metric("Approved Users", approved_users)
    c3.metric("Pending Users", pending_users)
    c4.metric("Admin Users", admin_users)

    st.divider()

    st.subheader("📋 Registered Users")

    if users:
        df = pd.DataFrame(users)

        display_columns = [
            col for col in [
                "email",
                "full_name",
                "role",
                "approved",
                "created_at"
            ] if col in df.columns
        ]

        st.dataframe(
            df[display_columns],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No users registered yet.")

except Exception as e:
    st.error("Unable to load user details.")
    st.caption(str(e))

st.divider()

st.subheader("⚙️ System Information")

s1, s2, s3 = st.columns(3)

s1.metric("Application", "Online")
s2.metric("Authentication", "Supabase")
s3.metric("Monitoring Mode", "Simulation")
