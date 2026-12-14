"""Study Resources page featuring open-access SDG 4 learning platforms."""

import pandas as pd
import streamlit as st

from utils.constants import STUDY_RESOURCES

st.session_state.setdefault("saved_resources", [])

st.title(":material/menu_book: Study Resources")
st.caption(
    "Curated, free open-access educational platforms supporting UN SDG 4 (Quality Education)."
)

categories = sorted({item["Category"] for item in STUDY_RESOURCES})

import urllib.parse

st.subheader("Find more learning resources")

col_search, col_button = st.columns([5, 1], vertical_alignment="bottom")

with col_search:
    web_query = st.text_input(
        "Search any topic",
        placeholder="e.g. Python, AI, Machine Learning, SQL...",
        label_visibility="collapsed",
        key="web_resource_search",
    )

with col_button:
    search_url = (
        "https://www.google.com/search?q="
        + urllib.parse.quote_plus(web_query + " learning resources")
    )

    st.link_button(
        "Search",
        search_url,
        disabled=not web_query.strip(),
        width="stretch",
    )
