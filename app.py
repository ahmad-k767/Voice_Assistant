
import streamlit as st

from llm_brain import get_ai_response
from text_to_speech import speak_text
from speech_to_text import transcribe_audio


# PAGE SETTINGS
st.set_page_config(
    page_title="My Voice Assistant",
    page_icon="🎙️",
    layout="centered"
)


# SESSION STATE
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# PAGE TITLE
st.title("🎙️ My Voice Assistant")
st.write("Welcome! Ask me in Urdu or English.")


# TEXT INPUT
st.subheader("⌨️ Ask by Typing")

question = st.text_input("Enter your question:")

if st.button("Get Answer"):
    if question.strip():

        with st.spinner("Thinking..."):
            response = get_ai_response(
                question,
                st.session_state.chat_history
            )

        st.session_state.chat_history.append({
            "question": question,
            "answer": response
        })

        st.write("**You:**", question)
        st.write("**Assistant:**", response)

        if response:
            speak_text(response)

    else:
        st.warning("Please enter your question.")


st.divider()


# VOICE INPUT
st.subheader("🎤 Ask by Voice")

audio = st.audio_input("Record your voice")

if audio is not None:

    if st.button("Convert Voice to Text"):

        with st.spinner("Converting your voice to text..."):
            question = transcribe_audio(audio.getvalue())

        st.write("**Your Question:**", question)

        if question and question.strip():

            with st.spinner("Thinking..."):
                response = get_ai_response(
                    question,
                    st.session_state.chat_history
                )

            st.session_state.chat_history.append({
                "question": question,
                "answer": response
            })

            st.write("**Assistant:**", response)

            if response:
                speak_text(response)


st.divider()


# CONVERSATION HISTORY
st.subheader("💬 Conversation History")

if st.session_state.chat_history:

    for index, chat in enumerate(
        st.session_state.chat_history,
        start=1
    ):
        st.markdown(f"**Conversation {index}**")
        st.write("**You:**", chat["question"])
        st.write("**Assistant:**", chat["answer"])
        st.divider()

else:
    st.info("No conversations yet. Ask your first question!")


# CLEAR HISTORY
if st.button("Clear Conversation History"):
    st.session_state.chat_history = []
    st.rerun()
