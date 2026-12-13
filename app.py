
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

    # AI Features
    st.markdown(
        '<div class="sidebar-heading">AI Features</div>',
        unsafe_allow_html=True
    )

    st.page_link(risk, label="AI Risk Prediction", icon="📊")
    st.page_link(anomaly, label="AI Anomaly Detection", icon="🔍")
    st.page_link(gas_prediction, label="AI Gas Prediction", icon="📈")

    # Data Analytics
    st.markdown(
        '<div class="sidebar-heading">Data Analytics</div>',
        unsafe_allow_html=True
    )

    st.page_link(history, label="Sensor History", icon="📊")

    st.markdown("---")

    st.markdown(f"👤 **{st.session_state.username}**")

    st.success("🟢 System Online")

    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()


# ---------------- RUN SELECTED PAGE ----------------

navigation.run()
