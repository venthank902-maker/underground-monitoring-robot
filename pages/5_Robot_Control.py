
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Robot Control",
    page_icon="🤖",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background: #f1f8ff;
}

.main .block-container {
    padding-top: 2rem;
}

.robot-banner {
    background: linear-gradient(120deg, #123451, #07869a);
    padding: 42px 30px;
    border-radius: 22px;
    color: white;
    margin-bottom: 30px;
    box-shadow: 0 10px 25px rgba(0, 130, 170, 0.18);
}

.robot-banner h1 {
    color: white;
    font-size: 32px;
    font-weight: bold;
    margin-bottom: 30px;
}

.robot-banner p {
    color: white;
    font-size: 15px;
    margin: 10px 0;
}

div.stButton > button {
    background: linear-gradient(90deg, #1674e8, #08a7c9);
    color: white;
    border: none;
    border-radius: 10px;
    height: 45px;
    font-weight: bold;
}

div.stButton > button:hover {
    color: white;
    border: 1px solid #00cfff;
    box-shadow: 0 0 12px #00bfff;
}

</style>
""", unsafe_allow_html=True)

# ---------------- BLUE TITLE BANNER ----------------
st.markdown("""
<div class="robot-banner">
    <h1>⚙️ LIVE ROBOT CONTROL</h1>
    <p>Underground Robot Monitoring System</p>
    <p>3D Mechanical Hand Movement & Control</p>
</div>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "hand_pose" not in st.session_state:
    st.session_state.hand_pose = "open"

# ---------------- CONTROL TITLE ----------------
st.subheader("3D Mechanical Hand Control")
st.caption("Futuristic Robotic Movement System")

# ---------------- CONTROL BUTTONS ----------------
col1, col2 = st.columns(2)

with col1:
    if st.button("OPEN HAND", use_container_width=True):
        st.session_state.hand_pose = "open"

with col2:
    if st.button("CLOSE HAND", use_container_width=True):
        st.session_state.hand_pose = "closed"

if st.session_state.hand_pose == "open":
    st.success("Mechanical Hand: OPEN")
else:
    st.warning("Mechanical Hand: CLOSED")

pose = st.session_state.hand_pose

# ---------------- 3D ANIMATION ----------------
html_code = """
<!DOCTYPE html>
<html>
<head>
<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    background: transparent;
    font-family: Arial;
}

.scene {
    height: 530px;
    display: flex;
    align-items: center;
    justify-content: center;
    perspective: 1000px;
    overflow: hidden;
}

.hand {
    position: relative;
    width: 340px;
    height: 430px;
    transform-style: preserve-3d;
    animation: float 3s ease-in-out infinite;
}

@keyframes float {
    0%, 100% { transform: translateY(0) rotateY(-12deg); }
    50% { transform: translateY(-12px) rotateY(12deg); }
}

/* PALM */
.palm {
    position: absolute;
    width: 155px;
    height: 175px;
    left: 92px;
    top: 180px;
    border-radius: 45px 45px 38px 38px;
    background: linear-gradient(
        135deg,
        #d9f8ff,
        #2586b5,
        #102c54
    );
    border: 3px solid #61eaff;
    box-shadow:
        0 0 20px #00cfff,
        inset 0 0 25px #9cecff;
    transform: translateZ(25px);
}

/* WRIST */
.wrist {
    position: absolute;
    width: 100px;
    height: 105px;
    left: 120px;
    top: 335px;
    border-radius: 15px 15px 35px 35px;
    background: linear-gradient(
        90deg,
        #12365a,
        #7bdfff,
        #16466e
    );
    border: 3px solid #42dfff;
    box-shadow: 0 0 20px #00bfff;
}

.wrist:after {
    content: "";
    position: absolute;
    width: 70px;
    height: 8px;
    background: #a3f6ff;
    left: 12px;
    top: 35px;
    box-shadow: 0 20px 0 #38bce8;
}

/* FINGERS */
.finger {
    position: absolute;
    bottom: 210px;
    width: 29px;
    height: 145px;
    transform-origin: bottom center;
    transition: transform 1s ease;
    transform-style: preserve-3d;
}

.segment {
    width: 29px;
    height: 43px;
    margin-bottom: 3px;
    border-radius: 12px;
    background: linear-gradient(
        90deg,
        #103c65,
        #a4edff,
        #1679a7
    );
    border: 2px solid #65eaff;
    box-shadow: 0 0 9px #00cfff;
}

.joint {
    width: 23px;
    height: 9px;
    margin: auto;
    border-radius: 10px;
    background: #d2fbff;
    box-shadow: 0 0 10px #00d9ff;
}

.index { left: 112px; }
.middle { left: 151px; }
.ring { left: 190px; }
.little { left: 229px; }

.closed .index { transform: rotate(65deg); }
.closed .middle { transform: rotate(72deg); }
.closed .ring { transform: rotate(78deg); }
.closed .little { transform: rotate(85deg); }

/* THUMB */
.thumb {
    position: absolute;
    width: 32px;
    height: 105px;
    left: 65px;
    top: 225px;
    transform-origin: bottom center;
    transform: rotate(45deg);
    transition: transform 1s ease;
}

.thumb .segment {
    height: 45px;
}

.closed .thumb {
    transform: rotate(105deg);
}

/* LIGHT */
.light {
    position: absolute;
    left: 158px;
    top: 260px;
    width: 22px;
    height: 22px;
    border-radius: 50%;
    background: #00f5ff;
    box-shadow: 0 0 12px #00f5ff, 0 0 30px #00f5ff;
    animation: glow 1.5s infinite alternate;
}

@keyframes glow {
    from { opacity: .4; }
    to { opacity: 1; }
}

/* FINGER DETAILS */
.label {
    position: absolute;
    bottom: 12px;
    width: 100%;
    text-align: center;
    color: #69eaff;
    font-size: 13px;
    letter-spacing: 3px;
}
</style>
</head>

<body>

<div class="scene">
    <div class="hand POSE">

        <div class="finger index">
            <div class="segment"></div>
            <div class="joint"></div>
            <div class="segment"></div>
            <div class="joint"></div>
            <div class="segment"></div>
        </div>

        <div class="finger middle">
            <div class="segment"></div>
            <div class="joint"></div>
            <div class="segment"></div>
            <div class="joint"></div>
            <div class="segment"></div>
        </div>

        <div class="finger ring">
            <div class="segment"></div>
            <div class="joint"></div>
            <div class="segment"></div>
            <div class="joint"></div>
            <div class="segment"></div>
        </div>

        <div class="finger little">
            <div class="segment"></div>
            <div class="joint"></div>
            <div class="segment"></div>
            <div class="joint"></div>
            <div class="segment"></div>
        </div>

        <div class="palm"></div>

        <div class="thumb">
            <div class="segment"></div>
            <div class="joint"></div>
            <div class="segment"></div>
        </div>

        <div class="light"></div>
        <div class="wrist"></div>

        <div class="label">MECHANICAL HAND</div>

    </div>
</div>

</body>
</html>
"""

html_code = html_code.replace("POSE", pose)

components.html(html_code, height=540, scrolling=False)

# ---------------- STATUS ----------------
st.divider()

st.subheader("Mechanical Hand Status")

c1, c2, c3 = st.columns(3)

c1.metric("Hand Position", pose.upper())
c2.metric("Control Mode", "Manual")
c3.metric("System", "Active")

st.info(
    "3D Mechanical Hand Simulation - "
    "Visual demonstration only. "
    "Not connected to a physical robot."
)
