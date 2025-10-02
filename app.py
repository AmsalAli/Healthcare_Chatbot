import streamlit as st
import requests
import json

st.set_page_config(page_title="UniBot - Healthcare Chatbot", page_icon="🩺")

st.title("UniBot — Healthcare Triage Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

def send_to_rasa(message: str, rasa_url: str) -> str:
    """Send the user's message to a Rasa server (REST webhook) and return the bot reply.

    If the Rasa server is unreachable or returns no text, returns a friendly fallback message.
    """
    payload = {"message": message}
    headers = {"Content-Type": "application/json"}
    try:
        resp = requests.post(rasa_url, data=json.dumps(payload), headers=headers, timeout=8)
        resp.raise_for_status()
        data = resp.json()
        if isinstance(data, list) and len(data) > 0:
            # Rasa REST webhook typically returns a list of messages
            first = data[0]
            return first.get("text") or first.get("custom", "I'm sorry, I didn't understand that.")
        return "I'm sorry, I didn't understand that."
    except requests.exceptions.RequestException as e:
        return f"Error connecting to Rasa server: {e}"


with st.sidebar:
    st.header("Connection")
    rasa_host = st.text_input("Rasa REST endpoint", value="http://localhost:5005/webhooks/rest/webhook")
    st.markdown("---")
    st.markdown("Deploy notes: when deploying to Streamlit Community, point this to your hosted Rasa API or keep Rasa inside the same deployment (not recommended).")

st.subheader("Chat")

# Render chat history
for msg in st.session_state.messages:
    role = msg.get("role")
    content = msg.get("content")
    with st.chat_message(role):
        st.markdown(content)

user_input = st.chat_input("Describe your symptoms or ask a health question...")
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Call Rasa
    reply = send_to_rasa(user_input, rasa_host)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)
