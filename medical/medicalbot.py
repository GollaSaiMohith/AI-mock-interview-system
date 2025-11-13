import streamlit as st
import google.generativeai as genai
from gtts import gTTS
import os
import uuid
import base64

# --- Gemini Configuration ---
genai.configure(api_key="AIzaSyATGhr8sfppjSr3i8CGFDF89RsZLj5xDmU")  # Replace with your actual key

# Use Gemini 1.5 or 2.0 that supports chat (gemini-pro preferred)
model = genai.GenerativeModel(
    model_name="gemini-2.0-flash",  # or "gemini-1.5-pro", not "gemini-2.0-flash"
    system_instruction="You are a medical assistant. Only answer health-related questions. If a non-medical question is asked, politely decline."
)

# Start the chat
if 'chat' not in st.session_state:
    st.session_state.chat = model.start_chat()
    st.session_state.history = []
    # Greeting message
    greeting = "Hi, I am Sai Mohith. What is your problem?"
    st.session_state.history.append(("🤖", greeting))


# --- Streamlit UI ---
st.set_page_config(page_title="Medical Voice Bot", page_icon="🩺")
st.title("🩺 Medical Voice Chatbot")

# Display conversation history
for role, message in st.session_state.history:
    with st.chat_message(role):
        st.markdown(message)

# --- Input Area ---
user_input = st.chat_input("Ask your medical question...")

if user_input:
    # Add user input to history
    st.session_state.history.append(("user", user_input))
    with st.chat_message("user"):
        st.markdown(user_input)

    # Get response from Gemini
    with st.spinner("🩺 Thinking..."):
        response = st.session_state.chat.send_message(user_input)
        reply = response.text

        # Add to history
        st.session_state.history.append(("🤖", reply))

        # Display bot response
        with st.chat_message("🤖"):
            st.markdown(reply)

            # Convert reply to speech
            tts = gTTS(reply)
            file_name = f"speech_{uuid.uuid4()}.mp3"
            tts.save(file_name)

            # Convert audio to base64
            with open(file_name, "rb") as audio_file:
                audio_bytes = audio_file.read()
            b64 = base64.b64encode(audio_bytes).decode()
            audio_tag = f"""
            <audio autoplay controls>
            <source src="data:audio/mp3;base64,{b64}" type="audio/mp3">
            </audio>
            """
            st.markdown(audio_tag, unsafe_allow_html=True)
            os.remove(file_name)
