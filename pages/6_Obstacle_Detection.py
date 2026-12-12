
import streamlit as st
import pandas as pd
import random

# Initialize session state
defaults = {
    "obstacle_distance": 85,
    "obstacle_status": "CLEAR",
    "obstacle_history": [],
    "obstacle_logs": ["Obstacle detection system initialized."],
    "robot_auto_stop": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value.copy() if isinstance(value, list) else value


# Detection function
def scan_obstacle():

    distance = random.randint(5, 150)

    st.session_state.obstacle_distance = distance

    if distance <= 20:
        st.session_state.obstacle_status = "DANGER"
        st.session_state.robot_auto_stop = True
        message = "Obstacle detected! Robot stopped automatically."

    elif distance <= 50:
        st.session_state.obstacle_status = "WARNING"
        st.session_state.robot_auto_stop = False
        message = "Obstacle nearby. Reduce robot speed."

    else:
        st.session_state.obstacle_status = "CLEAR"
        st.session_state.robot_auto_stop = False
        message = "Path is clear. Safe to proceed in simulation."

    st.session_state.obstacle_history.append({
        "Scan": len(st.session_state.obstacle_history) + 1,
        "Distance (cm)": distance
    })

    st.session_state.obstacle_history = (
        st.session_state.obstacle_history[-30:]
    )

    st.session_state.obstacle_logs.insert(0, message)
    st.session_state.obstacle_logs = (
        st.session_state.obstacle_logs[:10]
    )


# Professional design
st.markdown("""
<style>
.stApp {
    background-color: #f3f6fc;
}

.hero {
    background: linear-gradient(120deg, #101c35, #284d70, #087f83);
    padding: 30px;
    border-radius: 16px;
    margin-bottom: 20px;
}

.hero h1 {
    color: white;
    font-size: 34px;
}

.hero p {
    color: #e0edf7;
}

.obstacle-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #dce5f0;
    min-height: 125px;
}

.obstacle-card h3 {
    color: #205574;
}

.obstacle-card p {
    color: #53657c;
}
</style>
""", unsafe_allow_html=True)


# Header
st.markdown("""
<div class="hero">
    <h1>🚧 OBSTACLE DETECTION SYSTEM</h1>
    <p>Smart Underground Robot Navigation & Safety System</p>
    <p>Distance Detection | Collision Prevention | Robot Safety</p>
</div>
""", unsafe_allow_html=True)

st.info("🧪 DEMO MODE - Simulated distance readings. No physical sensor connected.")


# Overview
st.subheader("📊 Detection Overview")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric(
        "📡 Obstacle Distance",
        f"{st.session_state.obstacle_distance} cm"
    )

with c2:
    st.metric(
        "🚦 Detection Status",
        st.session_state.obstacle_status
    )

with c3:
    st.metric(
        "🛑 Auto Stop",
        "ACTIVE" if st.session_state.robot_auto_stop else "INACTIVE"
    )


# Detection status
st.subheader("🚨 Obstacle Safety Status")

distance = st.session_state.obstacle_distance

if distance <= 20:
    st.error("🔴 DANGER! Obstacle detected very close. Stop the robot!")

elif distance <= 50:
    st.warning("🟡 WARNING! Obstacle detected nearby. Move carefully.")

else:
    st.success("🟢 PATH CLEAR! No nearby obstacle detected in simulation.")


# Distance visualization
st.subheader("📡 Distance Measurement")

st.progress(
    min(max(float(distance) / 150, 0.0), 1.0)
)

st.caption("Detection range: 0 cm to 150 cm | Warning: 50 cm | Danger: 20 cm")


# Scanner controls
st.divider()
st.subheader("🎮 Obstacle Scanner Control")

a, b = st.columns(2)

with a:
    if st.button("🔍 SCAN FOR OBSTACLES", use_container_width=True):
        scan_obstacle()
        st.rerun()

with b:
    if st.button("🔄 RESET SCANNER", use_container_width=True):
        st.session_state.obstacle_distance = 85
        st.session_state.obstacle_status = "CLEAR"
        st.session_state.obstacle_history = []
        st.session_state.obstacle_logs = ["Scanner reset."]
        st.session_state.robot_auto_stop = False
        st.rerun()


# Obstacle detection visualization
st.subheader("🛣️ Obstacle Detection View")

if distance <= 20:
    obstacle_color = "#dc2626"
    obstacle_text = "DANGER"
    obstacle_emoji = "🚧"
elif distance <= 50:
    obstacle_color = "#d97706"
    obstacle_text = "WARNING"
    obstacle_emoji = "⚠️"
else:
    obstacle_color = "#16a34a"
    obstacle_text = "CLEAR"
    obstacle_emoji = "✅"

st.markdown(f"""
<div class="obstacle-card" style="text-align:center;">
    <h2>🤖 &nbsp;&nbsp; {obstacle_emoji}</h2>
    <h3 style="color:{obstacle_color};">{obstacle_text}</h3>
    <h2 style="color:#243b53;">{distance} cm</h2>
    <p>Robot-to-obstacle simulated distance</p>
</div>
""", unsafe_allow_html=True)


# Distance history
st.subheader("📈 Obstacle Distance History")

if st.session_state.obstacle_history:

    history = pd.DataFrame(
        st.session_state.obstacle_history
    )

    st.line_chart(
        history.set_index("Scan")[["Distance (cm)"]],
        height=300
    )

    st.dataframe(
        history,
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("Click SCAN FOR OBSTACLES to collect distance readings.")


# Working information
st.subheader("⚙️ Obstacle Detection Process")

c4, c5 = st.columns(2)

with c4:
    st.markdown("""
    <div class="obstacle-card">
        <h3>📡 Distance Measurement</h3>
        <p>Measures the simulated distance between
        the robot and nearby obstacles.</p>
    </div>
    """, unsafe_allow_html=True)

with c5:
    st.markdown("""
    <div class="obstacle-card">
        <h3>🛑 Collision Prevention</h3>
        <p>Demonstrates warning and automatic
        stop logic when obstacles are nearby.</p>
    </div>
    """, unsafe_allow_html=True)


# Activity log
st.subheader("📋 Detection Activity History")

for log in st.session_state.obstacle_logs:
    st.write("🔹 " + log)


# Footer
st.divider()

st.markdown("""
<div style="text-align:center; color:#718096;">
    <h4>🤖 UNDERGROUND MONITORING ROBOT</h4>
    <p>Obstacle Detection & Collision Prevention Module</p>
    <p>Python | Streamlit | Robotics Simulation</p>
</div>
""", unsafe_allow_html=True)
