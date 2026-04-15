import streamlit as st
import json

# ------------------------------
# Page configuration
# ------------------------------
st.set_page_config(
    page_title="Student NLP Chatbot",
    page_icon="🤖",
    layout="centered"
)

# ------------------------------
# Load intents
# ------------------------------
with open("intents.json", "r", encoding="utf-8") as file:
    intents = json.load(file)

# ------------------------------
# Header UI
# ------------------------------
st.image("assets/chatbot_icon.png", width=120)
st.title("🤖 Student NLP Chatbot")
st.subheader("Your AI learning assistant for Python, ML, NLP, career & projects")

# ------------------------------
# Session memory
# ------------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ------------------------------
# Response logic
# ------------------------------
def get_response(text):
    text = text.lower()

    for intent in intents["intents"]:
        for pattern in intent["patterns"]:
            if pattern in text:
                return intent["response"]

    return "Sorry, I couldn't understand that. Please try asking about Python, ML, NLP, career, or projects."

# ------------------------------
# Input section
# ------------------------------
user_input = st.text_input("💬 Ask your question:")

if st.button("Send"):
    if user_input.strip():
        response = get_response(user_input)

        st.session_state.chat_history.append(("You", user_input))
        st.session_state.chat_history.append(("Bot", response))

# ------------------------------
# Chat display
# ------------------------------
st.markdown("---")
st.subheader("📝 Chat History")

for sender, message in st.session_state.chat_history:
    if sender == "You":
        st.markdown(f"**🧑 {sender}:** {message}")
    else:
        st.markdown(f"**🤖 {sender}:** {message}")