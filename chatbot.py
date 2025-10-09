import streamlit as st
from google import genai

# Initialize the Gemini client
client = genai.Client(api_key="AIzaSyDuTOJ75sLAAJPlMGOOBxjIzWJvqZ_uEx8")

# Set up the Streamlit app
st.title("💬 Gemini Chatbot")
st.write("Ask me anything!")

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    st.write(message)

# User input
user_input = st.text_input("You:")

if user_input:
    # Add user message to chat history
    st.session_state.messages.append(f"You: {user_input}")

    # Send user input to Gemini API
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_input
    )

    # Display Gemini's response
    bot_reply = response.text
    st.session_state.messages.append(f"Gemini: {bot_reply}")













