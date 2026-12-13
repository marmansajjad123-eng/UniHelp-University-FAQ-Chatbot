
import streamlit as st
from chatbot import get_answer

st.set_page_config(
    page_title="AI University Assistant",
    page_icon="🎓",
    layout="centered"
)

# Custom design
st.markdown("""
<style>
.stApp {
    background-color: #f5f8ff;
}

.main-title {
    text-align: center;
    color: #173b70;
    font-size: 34px;
    font-weight: 800;
}

.subtitle {
    text-align: center;
    color: #64748b;
    margin-bottom: 30px;
}

div[data-testid="stChatMessage"] {
    background: white;
    border: 1px solid #e2e8f0;
    border-radius: 15px;
    padding: 14px;
    margin-bottom: 12px;
}

</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<div class="main-title">🎓 AI University Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your smart companion for university learning</div>',
    unsafe_allow_html=True
)

# Sidebar
with st.sidebar:

    st.title("🎓 Uni Assistant")

    st.write("Your personal AI study companion.")

    if st.button("➕ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.caption("Powered by Google Gemini AI")
    st.caption("Version 1.0")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Welcome
if not st.session_state.messages:
    st.info(
        "👋 Hello! Ask me anything about university, "
        "programming, studies or general knowledge."
    )

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# Input
user_question = st.chat_input("💬 Ask your question here...")

if user_question:

    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):
        st.write(user_question)

    # Recent conversation only
    history = st.session_state.messages[-6:]

    conversation = "\n".join(
        f'{m["role"]}: {m["content"]}'
        for m in history
    )

    try:

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                answer, response_time = get_answer(conversation)

                st.write(answer)

                st.caption(
                    f"⚡ Response generated in {response_time} seconds"
                )

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    except Exception as e:

        st.error(f"Something went wrong: {e}")
