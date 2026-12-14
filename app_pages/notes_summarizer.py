"""Notes Summarizer page connected to the Groq API."""

import math

import streamlit as st

from utils.ai_client import AIClientError, MAX_NOTES_CHARS, summarize_notes

SUMMARY_STYLES = ["Short Summary", "Detailed Summary", "Key Points"]


def _render_summary_metrics(
    words: int,
    chars: int,
    lines: int,
    read_minutes: int,
    style: str,
    level: str,
) -> None:
    """Display text statistics and active summary settings."""
    with st.container(horizontal=True):
        st.metric("Words", f"{words:,}", border=True)
        st.metric("Characters", f"{chars:,}", border=True)
        st.metric("Lines", f"{lines:,}", border=True)
        st.metric("Est. read", f"{read_minutes} min", border=True)

    st.caption(f"Summary style: **{style}** | Level: **{level}**")


st.session_state.setdefault("notes_last_summary", None)

st.title(":material/summarize: Notes Summarizer")
st.caption(
    "Organize lecture notes and reading material into clear, digestible takeaways."
)

col_input, col_output = st.columns([3, 2])

notes_text = ""
submitted = False
study_level = st.session_state.get("study_level", "Undergraduate")

with col_input:
    with st.container(border=True):
        st.subheader("Input study notes")

        source_mode = st.segmented_control(
            "Input source",
            ["Paste text", "Upload text file"],
            default="Paste text",
            key="notes_source_mode",
        )

        if source_mode == "Upload text file":
            uploaded_file = st.file_uploader(
                "Upload a plain-text or Markdown file",
                type=["txt", "md"],
                key="notes_file_uploader",
            )
            if uploaded_file is not None:
                notes_text = uploaded_file.getvalue().decode("utf-8", errors="replace")
                st.caption(f"Loaded file: `{uploaded_file.name}`")
        else:
            notes_text = st.text_area(
                "Paste your notes here",
                height=240,
                placeholder="Paste lecture notes, textbook excerpts, or study outlines...",
                key="notes_text_input",
            )

        summary_style = st.selectbox(
            "Summary style",
            SUMMARY_STYLES,
            key="notes_summary_style",
        )

        include_examples = st.checkbox(
            "Include labeled additional examples (beyond source notes)",
            value=False,
            key="notes_include_examples",
            help="Off by default. Summaries stay strictly limited to your notes unless enabled.",
        )

        st.caption(
            f"Target learner level: **{study_level}** · Maximum input: {MAX_NOTES_CHARS:,} characters"
        )

        submitted = st.button(
            "Summarize notes",
            type="primary",
            icon=":material/summarize:",
            width="stretch",
        )

with col_output:
    with st.container(border=True, height="stretch"):
        st.subheader("Summary workspace")

        if submitted:
            cleaned_notes = notes_text.strip()
            if not cleaned_notes:
                st.session_state.notes_last_summary = None
                st.warning(
                    "Please paste study notes or upload a `.txt` or `.md` file before submitting.",
                    icon=":material/warning:",
                )
            elif len(cleaned_notes) > MAX_NOTES_CHARS:
                st.session_state.notes_last_summary = None
                st.warning(
                    f"Your notes are {len(cleaned_notes):,} characters long, which exceeds "
                    f"the {MAX_NOTES_CHARS:,}-character limit. Please split your notes into "
                    "smaller sections and try again.",
                    icon=":material/warning:",
                )
            else:
                word_count = len(cleaned_notes.split())
                char_count = len(cleaned_notes)
                line_count = len(cleaned_notes.splitlines())
                read_minutes = max(1, math.ceil(word_count / 200))

                _render_summary_metrics(
                    words=word_count,
                    chars=char_count,
                    lines=line_count,
                    read_minutes=read_minutes,
                    style=summary_style,
                    level=study_level,
                )

                try:
                    with st.spinner("Generating AI summary..."):
                        summary_output = summarize_notes(
                            notes_text=cleaned_notes,
                            summary_style=summary_style,
                            study_level=study_level,
                            include_additional_examples=include_examples,
                        )
                except AIClientError as exc:
                    st.session_state.notes_last_summary = None
                    st.error(str(exc), icon=":material/error:")
                else:
                    st.session_state.notes_last_summary = {
                        "summary": summary_output,
                        "style": summary_style,
                        "level": study_level,
                        "words": word_count,
                        "chars": char_count,
                        "lines": line_count,
                        "read_minutes": read_minutes,
                    }
                    st.markdown(summary_output)
        elif st.session_state.notes_last_summary:
            saved = st.session_state.notes_last_summary
            _render_summary_metrics(
                words=saved["words"],
                chars=saved["chars"],
                lines=saved["lines"],
                read_minutes=saved["read_minutes"],
                style=saved["style"],
                level=saved["level"],
            )
            st.markdown(saved["summary"])
        else:
            st.write(
                "Add your study notes on the left, choose a summary style "
                "(**Short Summary**, **Detailed Summary**, or **Key Points**), "
                "and click **Summarize notes**."
            )
            st.caption(
                "Supports pasted study notes as well as uploaded `.txt` and `.md` files."
            )
