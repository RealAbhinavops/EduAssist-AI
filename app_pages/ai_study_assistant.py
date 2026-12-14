"""AI Study Assistant page connected to the Groq API."""

import streamlit as st

from utils.ai_client import AIClientError, generate_study_response

st.session_state.setdefault("assistant_messages", [])

st.title(":material/smart_toy: AI Study Assistant")
st.caption(
    "Conversational learning workspace designed to support inclusive, "
    "step-by-step academic guidance (UN SDG 4)."
)

# Study session controls
with st.container(border=True):
    col_subject, col_mode, col_actions = st.columns([2, 3, 1], vertical_alignment="bottom")

    with col_subject:
        subject = st.selectbox(
            "Subject area",
            [
                "General Study",
                "Mathematics",
                "Computer Science & AI",
                "Natural Sciences",
                "Humanities & Writing",
            ],
            key="assistant_subject",
        )

    with col_mode:
        mode = st.segmented_control(
            "Assistance mode",
            ["Explain concept", "Step-by-step help", "Study plan"],
            default="Explain concept",
            key="assistant_mode",
        )

    with col_actions:
        if st.button("Clear", icon=":material/delete_sweep:", width="stretch"):
            st.session_state.assistant_messages = []
            st.rerun()

active_mode = mode or "Explain concept"
study_level = st.session_state.get("study_level", "Undergraduate")

st.caption(
    f"Active context: **{study_level}** "
    f"| Subject: **{subject}** | Mode: **{active_mode}**"
)

# Conversation workspace
messages = st.session_state.get("assistant_messages", [])

if not messages:
    with st.container(border=True):
        st.subheader("Ready for your study question")
        st.write(
            "Ask any academic question below. Choose a subject area and response mode "
            "above to get clear, beginner-friendly explanations tailored to your level."
        )
        st.markdown(
            "**Example prompts you can try:**\n"
            "- *Explain how gradient descent works in simple terms.*\n"
            "- *Help me build a 5-day revision plan for linear algebra.*\n"
            "- *Walk through solving quadratic equations step by step.*"
        )
else:
    for msg in messages:
        role = msg.get("role", "user")
        if role == "assistant":
            with st.chat_message("assistant", avatar=":material/smart_toy:"):
                st.markdown(msg["content"])
                st.caption(f"{msg['subject']} · {msg['mode']}")
        else:
            with st.chat_message("user"):
                st.write(msg["content"])
                st.caption(f"{msg['subject']} · {msg['mode']} · {msg['level']}")

prompt = st.chat_input(
    "Ask a study question or describe a topic...",
    submit_mode="disable",
)

if prompt and prompt.strip():
    user_text = prompt.strip()
    user_entry = {
        "role": "user",
        "content": user_text,
        "subject": subject,
        "mode": active_mode,
        "level": study_level,
    }

    with st.chat_message("user"):
        st.write(user_text)
        st.caption(f"{subject} · {active_mode} · {study_level}")

    try:
        with st.spinner("Thinking through your question..."):
            reply = generate_study_response(
                messages=[*messages, user_entry],
                subject=subject,
                mode=active_mode,
                study_level=study_level,
            )
    except AIClientError as exc:
        st.error(str(exc), icon=":material/error:")
    else:
        assistant_entry = {
            "role": "assistant",
            "content": reply,
            "subject": subject,
            "mode": active_mode,
            "level": study_level,
        }
        st.session_state.assistant_messages.extend([user_entry, assistant_entry])

        with st.chat_message("assistant", avatar=":material/smart_toy:"):
            st.markdown(reply)
            st.caption(f"{subject} · {active_mode}")
