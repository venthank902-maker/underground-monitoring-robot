import streamlit as st

st.title("Robot Control")

if "position" not in st.session_state:
    st.session_state.position = 0

st.subheader("Robot Movement")

st.write("Robot Current Position:", st.session_state.position)

if st.button("Move Robot"):
    if st.session_state.position < 5:
        st.session_state.position += 1

if st.button("Reset Robot"):
    st.session_state.position = 0

st.progress(st.session_state.position / 5)

if st.session_state.position == 5:
    st.success("Robot Reached Destination!")
else:
    st.info("Robot is Moving...")

st.write("This is a Robot Movement Simulation.")
