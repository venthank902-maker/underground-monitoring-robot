
import streamlit as st
import pandas as pd

# Initialize robot simulation
defaults = {
    "robot_x": 0,
    "robot_y": 0,
    "robot_battery": 100,
    "robot_status": "Ready",
    "robot_distance": 0,
    "robot_moves": 0,
    "robot_history": [{"Step": 0, "X": 0, "Y": 0}],
    "robot_log": ["Robot system initialized."]
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value.copy() if isinstance(value, list) else value


# Robot movement function
def move_robot(direction, dx, dy):

    if st.session_state.robot_battery <= 0:
        st.session_state.robot_status = "Battery Empty"
        st.warning("Battery is empty. Reset simulation to continue.")
        return

    st.session_state.robot_x += dx
    st.session_state.robot_y += dy
    st.session_state.robot_battery = max(
        0, st.session_state.robot_battery - 1
    )
    st.session_state.robot_distance += 1
    st.session_state.robot_moves += 1
    st.session_state.robot_status = "Moving " + direction

    st.session_state.robot_history.append({
        "Step": st.session_state.robot_moves,
        "X": st.session_state.robot_x,
        "Y": st.session_state.robot_y
    })

    st.session_state.robot_log.insert(
        0, f"Step {st.session_state.robot_moves}: {direction}"
    )

    st.session_state.robot_history = st.session_state.robot_history[-30:]
    st.session_state.robot_log = st.session_state.robot_log[:10]


# Design
st.markdown("""
<style>
.stApp {
    background-color: #f3f6fc;
}

.hero {
    background: linear-gradient(120deg, #081d38, #174c78, #087e87);
    padding: 30px;
    border-radius: 16px;
    margin-bottom: 20px;
}

.hero h1 {
    color: white;
    font-size: 34px;
}

.hero p {
    color: #dcecff;
    font-size: 16px;
}

.robot-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #dce5f0;
    min-height: 110px;
}

.robot-card h3 {
    color: #174c78;
}

.robot-card p {
    color: #52647a;
}

.stButton button {
    border-radius: 10px;
    min-height: 48px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)


# Header
st.markdown("""
<div class="hero">
    <h1>🤖 ROBOT CONTROL CENTER</h1>
    <p>Underground Remote Robot Navigation System</p>
    <p>Movement Control | Position Tracking | Robot Status</p>
</div>
""", unsafe_allow_html=True)

st.info("🧪 SIMULATION MODE - Commands are simulated. No physical robot is connected.")


# System overview
st.subheader("📊 Robot System Overview")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("🔋 Battery", f"{st.session_state.robot_battery}%")

with c2:
    st.metric("📍 X Position", st.session_state.robot_x)

with c3:
    st.metric("📍 Y Position", st.session_state.robot_y)

with c4:
    st.metric("🛣️ Distance", f"{st.session_state.robot_distance} units")

st.progress(st.session_state.robot_battery / 100)

# Robot status
st.subheader("⚙️ Robot Status")

if st.session_state.robot_battery <= 0:
    st.error("🔴 Battery Empty")
elif st.session_state.robot_status == "Stopped":
    st.warning("🟡 Robot Stopped")
elif st.session_state.robot_status == "Ready":
    st.success("🟢 Robot Ready")
else:
    st.info(f"🔵 {st.session_state.robot_status}")

# Robot movement
st.divider()
st.subheader("🎮 Remote Movement Control")

st.markdown("""
<div class="robot-card">
<h3>🕹️ Navigation Controller</h3>
<p>Use the direction buttons to control the simulated robot movement.</p>
</div>
""", unsafe_allow_html=True)

st.write("")

# Direction buttons
left_space, control, right_space = st.columns([1, 2, 1])

with control:
    _, forward, _ = st.columns([1, 2, 1])

    with forward:
        if st.button("⬆️ FORWARD", use_container_width=True):
            move_robot("Forward", 0, 1)

    left, stop, right = st.columns(3)

    with left:
        if st.button("⬅️ LEFT", use_container_width=True):
            move_robot("Left", -1, 0)

    with stop:
        if st.button("🛑 STOP", use_container_width=True):
            st.session_state.robot_status = "Stopped"
            st.session_state.robot_log.insert(0, "Robot stopped.")
            st.session_state.robot_log = st.session_state.robot_log[:10]

    with right:
        if st.button("➡️ RIGHT", use_container_width=True):
            move_robot("Right", 1, 0)

    _, backward, _ = st.columns([1, 2, 1])

    with backward:
        if st.button("⬇️ BACKWARD", use_container_width=True):
            move_robot("Backward", 0, -1)

# Reset
st.write("")

r1, r2 = st.columns(2)

with r1:
    if st.button("🔄 RESET ROBOT", use_container_width=True):
        st.session_state.robot_x = 0
        st.session_state.robot_y = 0
        st.session_state.robot_battery = 100
        st.session_state.robot_status = "Ready"
        st.session_state.robot_distance = 0
        st.session_state.robot_moves = 0
        st.session_state.robot_history = [
            {"Step": 0, "X": 0, "Y": 0}
        ]
        st.session_state.robot_log = ["Robot simulation reset."]
        st.rerun()

with r2:
    if st.button("🛑 EMERGENCY STOP", type="primary",
                 use_container_width=True):
        st.session_state.robot_status = "Stopped"
        st.session_state.robot_log.insert(0, "Emergency stop activated.")
        st.session_state.robot_log = st.session_state.robot_log[:10]
        st.rerun()

# Position tracking
st.divider()
st.subheader("📍 Robot Position Tracking")

p1, p2 = st.columns(2)

with p1:
    st.metric(
        "Current Coordinates",
        f"({st.session_state.robot_x}, {st.session_state.robot_y})"
    )

with p2:
    st.metric("Total Movements", st.session_state.robot_moves)

history = pd.DataFrame(st.session_state.robot_history)

st.line_chart(
    history.set_index("Step")[["X", "Y"]],
    height=300
)

st.caption("Simulated robot coordinate history.")

# Activity log
st.subheader("📋 Robot Activity History")

for event in st.session_state.robot_log:
    st.write("🔹 " + event)

# Footer
st.divider()

st.markdown("""
<div style="text-align:center; color:#718096;">
<h4>🤖 UNDERGROUND MONITORING ROBOT</h4>
<p>Remote Robot Control Module</p>
<p>Python | Streamlit | Robotics Simulation</p>
</div>
""", unsafe_allow_html=True)

