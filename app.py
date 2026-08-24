import streamlit as st
import ollama

# Page configuration
st.set_page_config(
    page_title="StudyMate AI",
    page_icon="🎓",
    layout="centered"
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------- HEADER ----------

st.title("🎓 StudyMate AI")
st.caption("Your local AI study assistant powered by Gemma 3:1B")

st.divider()

# ---------- SIDEBAR ----------

with st.sidebar:
    st.header("⚙️ Study Settings")

    subject = st.selectbox(
        "📚 Choose a subject",
        [
            "General",
            "Artificial Intelligence",
            "Machine Learning",
            "Python",
            "Computer Networks",
            "Operating Systems",
            "Database Management Systems"
        ]
    )

    level = st.selectbox(
        "🎯 Difficulty",
        [
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    )

    st.divider()

    st.subheader("✨ Quick Actions")

    if st.button("🧠 Explain a Concept"):
        st.session_state.quick_prompt = (
            f"Explain an important {subject} concept "
            f"at {level} level in simple words."
        )

    if st.button("📝 Create a Quiz"):
        st.session_state.quick_prompt = (
            f"Create 5 quiz questions about {subject} "
            f"at {level} level. Include answers."
        )

    if st.button("📋 Give Study Tips"):
        st.session_state.quick_prompt = (
            f"Give me 5 useful study tips for {subject} "
            f"at {level} level."
        )

    st.divider()

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# ---------- DISPLAY CHAT HISTORY ----------

for message in st.session_state.messages:

    if message["role"] == "user":
        with st.chat_message("user"):
            st.write(message["content"])

    else:
        with st.chat_message("assistant"):
            st.write(message["content"])

# ---------- QUICK PROMPT ----------

quick_prompt = st.session_state.pop("quick_prompt", None)

# ---------- USER INPUT ----------

question = st.chat_input(
    f"Ask something about {subject}..."
)

if quick_prompt:
    question = quick_prompt

# ---------- AI RESPONSE ----------

if question:

    # Display user question
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.write(question)

    # Prepare prompt
    system_prompt = f"""
You are StudyMate AI, a helpful educational assistant.

Subject: {subject}
Difficulty level: {level}

Explain concepts clearly and accurately.
Use simple examples when useful.
If the user asks for code, provide beginner-friendly code.
Keep answers educational and easy to understand.
"""

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    messages.extend(st.session_state.messages)

    # Generate response
    with st.chat_message("assistant"):

        with st.spinner("🤔 StudyMate is thinking..."):

            response = ollama.chat(
                model="gemma3:1b",
                messages=messages
            )

            answer = response["message"]["content"]

        st.write(answer)

    # Save response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )