"""Main entry point for EduAssist AI – An AI-Powered Smart Learning Assistant."""

import streamlit as st

from utils.constants import APP_NAME, APP_TAGLINE, SDG_LABEL, STUDY_LEVELS

st.set_page_config(
    page_title=f"{APP_NAME} | Smart Learning Assistant",
    page_icon=":material/school:",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Initialize shared session state defaults in one clear place.
st.session_state.setdefault("study_level", STUDY_LEVELS[1])
st.session_state.setdefault("assistant_messages", [])
st.session_state.setdefault("saved_resources", [])

# Configure sidebar navigation across all five modules.
pages = [
    st.Page("app_pages/home.py", title="Home", icon=":material/home:", default=True),
    st.Page(
        "app_pages/ai_study_assistant.py",
        title="AI Study Assistant",
        icon=":material/smart_toy:",
    ),
    st.Page(
        "app_pages/notes_summarizer.py",
        title="Notes Summarizer",
        icon=":material/summarize:",
    ),
    st.Page(
        "app_pages/quiz_generator.py",
        title="Quiz Generator",
        icon=":material/quiz:",
    ),
    st.Page(
        "app_pages/study_resources.py",
        title="Study Resources",
        icon=":material/menu_book:",
    ),
]

current_page = st.navigation(pages, position="sidebar")

with st.sidebar:
    st.caption(f":material/school: **{APP_NAME}**")
    st.caption(APP_TAGLINE)
    st.badge(SDG_LABEL, icon=":material/public:", color="blue")

    st.selectbox(
        "Learner level",
        options=STUDY_LEVELS,
        key="study_level",
        help="Used across study tools to tailor explanations and quizzes once AI is connected.",
    )


current_page.run()
