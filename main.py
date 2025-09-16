import streamlit as st
import requests
import os   


# 🔑 Your API key
API_KEY = os.getenv("FIREWORKS_API_KEY")
API_URL = "https://api.fireworks.ai/inference/v1/chat/completions"
MODEL = "accounts/fireworks/models/llama-v3p1-8b-instruct"  # public model for now

# Page setup
st.set_page_config(page_title="Sentient Chatbot by timmyy", page_icon="🤖", layout="wide")

# Sidebar branding
with st.sidebar:
    st.image("https://imgur.com/wygfWLb", width=120)  # replace with Sentient logo or your own
    st.markdown("### 🤖 Sentient AI Chatbot")
    st.markdown(
        "This chatbot is powered by **Fireworks AI** and will switch to **Sentient models** "
        "once access is granted.\n\nBuilt for the [Sentient](https://x.com/SentientAGI) community."
    )

# Header banner
st.image("https://imgur.com/wygfWLb", use_container_width=True)  # replace with your banner
st.title("💬 Sentient Chatbot")
st.caption("Ask me anything — I’ll respond with AI-generated insights!")

# Session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
if prompt := st.chat_input("Type your question here..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Prepare payload
    payload = {
        "model": MODEL,
        "max_tokens": 512,
        "temperature": 0.6,
        "messages": st.session_state.messages,
    }
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    # API request
    response = requests.post(API_URL, headers=headers, json=payload)

    if response.status_code == 200:
        data = response.json()
        reply = data["choices"][0]["message"]["content"]

        # Add assistant reply
        st.session_state.messages.append({"role": "assistant", "content": reply})
        with st.chat_message("assistant"):
            st.markdown(reply)
    else:
        st.error(f"API Error {response.status_code}: {response.text}")



