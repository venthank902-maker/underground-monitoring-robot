
import streamlit as st
import streamlit.components.v1 as components
import json
from streamlit_mic_recorder import speech_to_text

st.set_page_config(
    page_title="AI Voice Assistant",
    page_icon="🎙️",
    layout="wide"
)

# ---------------- CSS ----------------
st.markdown("""
<style>
.voice-title {
    background: linear-gradient(100deg,#082B63,#0879D1,#38BDF8);
    padding: 28px;
    border-radius: 16px;
    text-align: center;
    color: white;
    font-size: 32px;
    font-weight: bold;
    box-shadow: 0 5px 20px #1685d855;
}

.voice-subtitle {
    text-align: center;
    color: #60A5FA;
    margin: 12px 0 25px 0;
}

.voice-card {
    background: linear-gradient(135deg,#102B50,#174B80);
    padding: 22px;
    border-radius: 15px;
    color: white;
    border: 1px solid #3182CE;
    margin-bottom: 15px;
}

.mic-box {
    text-align: center;
    padding: 25px;
    border-radius: 18px;
    background: linear-gradient(135deg,#0B2852,#164E91);
    color: white;
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<div class="voice-title">
    🎙️ AI Voice Assistant
</div>
<div class="voice-subtitle">
    Smart Voice Control - Underground Monitoring Robot
</div>
""", unsafe_allow_html=True)

st.write("")

# ---------------- INTRODUCTION ----------------
st.markdown("""
<div class="voice-card">
    <h3>🤖 Welcome to AI Voice Assistant</h3>
    <p>
    Control the Underground Monitoring Robot software
    using simple voice commands.
    </p>
</div>
""", unsafe_allow_html=True)

# ---------------- VOICE INPUT ----------------
st.markdown("## 🎤 Voice Command")

st.info(
    "Click Start Recording, speak your command in English, "
    "then click Stop Recording."
)

voice_text = speech_to_text(
    language="en",
    start_prompt="🎤 Start Recording",
    stop_prompt="⏹️ Stop Recording",
    just_once=True,
    key="voice_assistant_input"
)

# ---------------- COMMAND PROCESSING ----------------

commands = {
    "temperature": (
        ["temperature", "show temperature", "open temperature"],
        "pages/1_Temperature.py",
        "Opening Temperature Monitoring page."
    ),
    "humidity": (
        ["humidity", "show humidity", "open humidity"],
        "pages/2_Humidity.py",
        "Opening Humidity Monitoring page."
    ),
    "gas": (
        ["gas", "gas level", "check gas", "show gas"],
        "pages/3_Gas.py",
        "Opening Gas Monitoring page."
    ),
    "alert": (
        ["alert", "show alert", "emergency alert"],
        "pages/4_Alert.py",
        "Opening Alert page."
    ),
    "robot control": (
        ["robot control", "control robot", "open robot"],
        "pages/5_Robot_Control.py",
        "Opening Robot Control page."
    ),
    "obstacle": (
        ["obstacle", "obstacle detection"],
        "pages/6_Obstacle_Detection.py",
        "Opening Obstacle Detection page."
    ),
    "battery": (
        ["battery", "battery status", "battery monitoring"],
        "pages/13_Battery_Monitoring.py",
        "Opening Battery Monitoring page."
    ),
    "camera": (
        ["camera", "live camera", "open camera"],
        "pages/14_Live_Camera.py",
        "Opening Live Camera page."
    ),
    "location": (
        ["robot location", "location tracking", "show location"],
        "pages/16_Robot_Location.py",
        "Opening Robot Location page."
    ),
    "help": (
        ["help", "user guide", "open help"],
        "pages/23_Help_User_Guide.py",
        "Opening Help and User Guide page."
    )
}

if voice_text:
    spoken = voice_text.lower().strip()

    st.markdown("### 📝 Recognized Command")
    st.success(voice_text)

    matched = False

    for name, (keywords, page, response) in commands.items():
        if any(keyword in spoken for keyword in keywords):

            st.markdown("### 🤖 Assistant Response")
            st.info(response)

            # Browser voice response
            safe_response = json.dumps(response)

            components.html(
                f"""
                <script>
                const message = new SpeechSynthesisUtterance(
                    {safe_response}
                );
                message.lang = "en-US";
                window.speechSynthesis.cancel();
                window.speechSynthesis.speak(message);
                </script>
                """,
                height=0
            )

            st.switch_page(page)
            matched = True
            break

    if not matched:
        response = (
            "Sorry, command not recognized. "
            "Please try a supported command."
        )

        st.warning(response)

        safe_response = json.dumps(response)

        components.html(
            f"""
            <script>
            const message = new SpeechSynthesisUtterance(
                {safe_response}
            );
            message.lang = "en-US";
            window.speechSynthesis.speak(message);
            </script>
            """,
            height=0
        )

# ---------------- EXAMPLE COMMANDS ----------------
st.markdown("---")
st.markdown("## 💬 Example Voice Commands")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="voice-card">
        <h4>🌡️ Environmental Monitoring</h4>
        <p>• Show temperature</p>
        <p>• Show humidity</p>
        <p>• Check gas level</p>
        <p>• Open alert</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="voice-card">
        <h4>🤖 Robot Operations</h4>
        <p>• Open robot control</p>
        <p>• Check obstacle</p>
        <p>• Show battery status</p>
        <p>• Show robot location</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("---")

st.markdown("""
<div style="text-align:center;color:#60A5FA;padding:15px">
    <b>Underground Monitoring Robot</b><br>
    AI Voice Assistant | Software Demo Simulation
</div>
""", unsafe_allow_html=True)
