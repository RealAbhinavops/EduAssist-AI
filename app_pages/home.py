
"""Modern home dashboard for EduAssist AI."""

import streamlit as st

from utils.constants import APP_NAME, FEATURE_CARDS, SDG_LABEL


# -------------------- Custom styling --------------------

st.markdown(
    """
    <style>
    .stMainBlockContainer {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .hero-section {
        background:
            radial-gradient(circle at 90% 15%,
                rgba(90, 145, 255, 0.30), transparent 32%),
            linear-gradient(125deg, #101b35 0%, #1d3764 55%, #28518a 100%);
        padding: 48px 42px;
        border-radius: 22px;
        margin-bottom: 22px;
        color: white;
        box-shadow: 0 12px 32px rgba(20, 45, 85, 0.18);
    }

    .hero-label {
        color: #b9d3ff;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 1.8px;
        text-transform: uppercase;
        margin-bottom: 18px;
    }

    .hero-title {
        color: #ffffff !important;
        font-size: clamp(36px, 4vw, 50px) !important;
        font-weight: 800;
        line-height: 1.12;
        letter-spacing: -1.5px;
        margin-bottom: 18px;
    }

    .hero-description {
        color: #dce7f8;
        font-size: 16px;
        line-height: 1.8;
        max-width: 720px;
    }

    .section-heading {
        font-size: 25px;
        font-weight: 750;
        letter-spacing: -0.5px;
        margin-top: 36px;
        margin-bottom: 7px;
    }

    .section-description {
        color: #8792a5;
        font-size: 14px;
        margin-bottom: 22px;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        border: 1px solid rgba(120, 145, 180, 0.22);
        border-radius: 16px;
        background: var(--secondary-background-color);
        box-shadow: 0 3px 12px rgba(20, 40, 75, 0.04);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }

    div[data-testid="stVerticalBlockBorderWrapper"]:hover {
        transform: translateY(-3px);
        box-shadow: 0 9px 24px rgba(35, 75, 135, 0.10);
    }

    .stButton > button {
        border-radius: 11px;
        font-weight: 650;
        min-height: 44px;
        transition: all 0.2s ease;
    }

    .stButton > button:hover {
        border-color: #4779ed;
        transform: translateY(-1px);
    }

    .home-footer {
        text-align: center;
        color: #8792a5;
        font-size: 13px;
        padding: 20px 0 5px;
        letter-spacing: 0.2px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# -------------------- Hero section --------------------

st.markdown(
    f"""
    <div class="hero-section">
        <div class="hero-label">
            ✦ YOUR PERSONAL AI LEARNING COMPANION
        </div>
        <h1 class="hero-title">
            Learn smarter.<br>
            Grow faster.
        </h1>
        <p class="hero-description">
            Welcome to <b>{APP_NAME}</b> — your AI-powered study companion.
            Understand difficult concepts, summarize your notes,
            practice with personalized quizzes, and discover free
            educational resources.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.caption(f"🌍 {SDG_LABEL}")


# -------------------- Quick actions --------------------

col1, col2 = st.columns(2)

with col1:
    if st.button(
        "💬 Start learning",
        type="primary",
        width="stretch",
    ):
        st.switch_page("app_pages/ai_study_assistant.py")

with col2:
    if st.button(
        "📚 Explore resources",
        width="stretch",
    ):
        st.switch_page("app_pages/study_resources.py")


# -------------------- Learning modules --------------------

st.markdown(
    '<div class="section-heading">'
    'What would you like to do today?'
    '</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="section-description">'
    'Choose a tool to make your learning easier and more effective.'
    '</div>',
    unsafe_allow_html=True,
)

for row_start in range(0, len(FEATURE_CARDS), 2):
    cols = st.columns(2)

    for col, card in zip(cols, FEATURE_CARDS[row_start:row_start + 2]):
        with col:
            with st.container(border=True):
                st.markdown(f"### {card['icon']} {card['title']}")
                st.write(card["description"])

                if st.button(
                    card["button_label"],
                    key=f"home_nav_{card['title']}",
                    width="stretch",
                    icon=":material/arrow_forward:",
                ):
                    st.switch_page(card["page_path"])


# -------------------- Footer --------------------

st.markdown("---")

st.markdown(
    """
    <div class="home-footer">
        EduAssist AI · Powered by Groq ·
        Supporting UN Sustainable Development Goal 4
    </div>
    """,
    unsafe_allow_html=True,
)
