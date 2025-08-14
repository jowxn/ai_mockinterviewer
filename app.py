import streamlit as st
import requests

st.set_page_config(page_title="AI Mock Interviewer", layout="centered")
st.title("🤖 AI Mock Interviewer")

if "chat" not in st.session_state:
    st.session_state.chat = []

user_input = st.text_input("Ask an interview question", key="input")

if st.button("Ask"):
    if user_input:
        response = requests.post(
            "http://localhost:8000/interview",  # Replace with Render URL after deployment
            json={"question": user_input}
        )
        data = response.json()
        answer = data.get("response", "")

        st.session_state.chat.append(("You", user_input))
        st.session_state.chat.append(("AI", answer))

for speaker, text in st.session_state.chat:
    st.markdown(f"**{speaker}:** {text}")