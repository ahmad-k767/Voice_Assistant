
import streamlit as st
from llm_brain import get_ai_response
from text_to_speech import speak_text
from speech_to_text import transcribe_audio

st.title("My Voice Assistant")

st.write("Welcome! Ask me in English or Urdu.")

audio = st.audio_input("Record your voice")

if audio is not None:
    if st.button("Convert Voice to Text"):
        question = transcribe_audio(audio.getvalue())

        st.write("Your Question:", question)

        response = get_ai_response(question)

        st.write("Assistant:", response)

        if response:
            speak_text(response)
