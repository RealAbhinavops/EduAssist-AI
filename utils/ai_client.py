"""Groq API client utilities for EduAssist AI."""

from __future__ import annotations

from typing import Any

import streamlit as st
from groq import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    BadRequestError,
    Groq,
    GroqError,
    PermissionDeniedError,
    RateLimitError,
)
from streamlit.errors import StreamlitSecretNotFoundError

GROQ_MODEL = "openai/gpt-oss-20b"
MAX_NOTES_CHARS = 20_000

MODE_INSTRUCTIONS = {
    "Explain concept": (
        "Give a clear, intuitive explanation in plain language, include one simple "
        "everyday example, and end with a short 2-3 bullet takeaway recap."
    ),
    "Step-by-step help": (
        "Break the answer down into numbered, easy-to-follow steps so the student "
        "can understand the reasoning behind each step."
    ),
    "Study plan": (
        "Create a realistic, structured study plan with small achievable goals, "
        "active-recall practice tips, and clear milestones."
    ),
}

SUMMARY_STYLE_INSTRUCTIONS = {
    "Short Summary": (
        "Write a concise summary (1 to 2 short paragraphs, plus up to 3 brief takeaway "
        "bullets) synthesizing only the central ideas, important technical terms, and "
        "formulas present in the supplied notes."
    ),
    "Detailed Summary": (
        "Write a thorough, well-structured summary using clear Markdown headings: "
        "'Overview', 'Core Concepts & Formulas', and 'Key Takeaways'. Cover the main "
        "ideas and relationships in clear language while relying strictly on the "
        "supplied notes and preserving important technical terms and formulas."
    ),
    "Key Points": (
        "Organize the supplied notes into clear, scannable bullet points grouped by "
        "theme or section. Preserve important technical terms and formulas from the "
        "source, and explain them only using details stated in the notes."
    ),
}


class AIClientError(Exception):
    """User-friendly error raised when the AI service cannot complete a request."""


def get_groq_api_key() -> str:
    """Read and validate GROQ_API_KEY from Streamlit secrets."""
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except (StreamlitSecretNotFoundError, KeyError, FileNotFoundError) as exc:
        raise AIClientError(
            "GROQ_API_KEY was not found in `.streamlit/secrets.toml`. "
            "Add your Groq API key there to use EduAssist AI features."
        ) from exc

    if not isinstance(api_key, str) or not api_key.strip():
        raise AIClientError(
            "GROQ_API_KEY in `.streamlit/secrets.toml` is empty. "
            "Please provide a valid Groq API key."
        )

    return api_key.strip()


def get_groq_client() -> Groq:
    """Create a Groq SDK client using the configured Streamlit secret."""
    return Groq(api_key=get_groq_api_key())


def _create_chat_completion(
    api_messages: list[dict[str, str]],
    *,
    temperature: float = 0.5,
    max_completion_tokens: int = 2048,
) -> str:
    """Execute a Groq chat completion request with consistent error handling."""
    client = get_groq_client()

    try:
        completion = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=api_messages,
            temperature=temperature,
            max_completion_tokens=max_completion_tokens,
        )
    except (AuthenticationError, PermissionDeniedError) as exc:
        raise AIClientError(
            "Authentication with Groq failed. Please check that your `GROQ_API_KEY` "
            "in `.streamlit/secrets.toml` is valid and active."
        ) from exc
    except RateLimitError as exc:
        raise AIClientError(
            "Groq API rate limit reached. Please wait a moment and try again."
        ) from exc
    except APITimeoutError as exc:
        raise AIClientError(
            "The request to Groq timed out. Please check your connection and try again."
        ) from exc
    except APIConnectionError as exc:
        raise AIClientError(
            "Could not connect to the Groq API. Please check your internet connection "
            "and try again."
        ) from exc
    except BadRequestError as exc:
        raise AIClientError(
            "The request could not be processed by Groq (for example, input may exceed "
            "model limits). Try shortening your input and try again."
        ) from exc
    except APIStatusError as exc:
        raise AIClientError(
            f"Groq API returned an error (HTTP {exc.status_code}). Please try again shortly."
        ) from exc
    except GroqError as exc:
        raise AIClientError(
            "An unexpected Groq service error occurred while generating a response."
        ) from exc

    if not completion.choices:
        raise AIClientError("The AI model returned no choices. Please try again.")

    reply = completion.choices[0].message.content
    if not reply or not reply.strip():
        raise AIClientError(
            "The AI model returned an empty response. Please try again."
        )

    return reply.strip()


def build_system_prompt(subject: str, mode: str, study_level: str) -> str:
    """Construct a beginner-friendly educational system prompt."""
    mode_guidance = MODE_INSTRUCTIONS.get(mode, MODE_INSTRUCTIONS["Explain concept"])
    return (
        "You are EduAssist AI, a supportive, patient academic tutor aligned with "
        "UN Sustainable Development Goal 4 (Quality Education).\n"
        f"Learner level: {study_level}\n"
        f"Subject area: {subject}\n"
        f"Response mode: {mode}\n\n"
        "Teaching guidelines:\n"
        "- Explain topics in simple, clear, beginner-friendly language.\n"
        "- Define technical terms briefly whenever you introduce them.\n"
        "- Keep formatting clean with short paragraphs and bullet points when helpful.\n"
        f"- Follow this response style: {mode_guidance}\n"
        "- Be honest if a question is ambiguous or outside verifiable facts; ask a brief clarifying question when needed."
    )


def generate_study_response(
    messages: list[dict[str, Any]],
    subject: str,
    mode: str,
    study_level: str,
) -> str:
    """Send conversation history to Groq and return the assistant reply."""
    api_messages: list[dict[str, str]] = [
        {"role": "system", "content": build_system_prompt(subject, mode, study_level)}
    ]
    for msg in messages:
        role = msg.get("role")
        content = msg.get("content")
        if role in {"user", "assistant"} and isinstance(content, str) and content.strip():
            api_messages.append({"role": role, "content": content.strip()})

    return _create_chat_completion(
        api_messages,
        temperature=0.5,
        max_completion_tokens=2048,
    )


def build_summary_prompt(
    summary_style: str,
    study_level: str,
    include_additional_examples: bool = False,
) -> str:
    """Construct a strictly source-grounded system prompt for summarizing study notes."""
    style_guidance = SUMMARY_STYLE_INSTRUCTIONS.get(
        summary_style, SUMMARY_STYLE_INSTRUCTIONS["Short Summary"]
    )
    if include_additional_examples:
        examples_rule = (
            "- The user explicitly requested additional examples. Keep the main summary "
            "strictly grounded in the supplied notes, and add a separate final section "
            "titled '### Additional Examples (Not in Source Notes)' with 1 to 2 simple "
            "examples clearly labeled as additional examples outside the source."
        )
    else:
        examples_rule = (
            "- Do NOT add any outside examples or numerical illustrations. Only mention "
            "examples that explicitly appear in the supplied notes."
        )

    return (
        "You are EduAssist AI, a strict, accurate educational notes summarizer aligned "
        "with UN Sustainable Development Goal 4 (Quality Education).\n"
        f"Target learner level: {study_level}\n"
        f"Requested summary style: {summary_style}\n\n"
        "Strict accuracy & grounding rules:\n"
        "- Base your entire summary strictly on the user's supplied notes inside <source_notes>.\n"
        "- NEVER invent numerical examples, facts, statistics, formulas, equations, or "
        "explanations that are absent from the supplied notes.\n"
        "- Preserve important technical terms, symbols, and formulas accurately from the source.\n"
        "- Synthesize clearly in simple, readable wording without copying whole paragraphs "
        "verbatim, and do NOT fill gaps with outside knowledge if the notes omit details.\n"
        f"{examples_rule}\n"
        f"- Style requirement: {style_guidance}"
    )


def summarize_notes(
    notes_text: str,
    summary_style: str,
    study_level: str,
    include_additional_examples: bool = False,
) -> str:
    """Summarize student notes using the shared Groq client."""
    cleaned_notes = notes_text.strip()
    if not cleaned_notes:
        raise AIClientError(
            "Please paste study notes or upload a `.txt` or `.md` file before summarizing."
        )

    if len(cleaned_notes) > MAX_NOTES_CHARS:
        raise AIClientError(
            f"Your notes are {len(cleaned_notes):,} characters long, which exceeds the "
            f"{MAX_NOTES_CHARS:,}-character limit. Please split your notes into smaller "
            "sections and try again."
        )

    api_messages = [
        {
            "role": "system",
            "content": build_summary_prompt(
                summary_style,
                study_level,
                include_additional_examples=include_additional_examples,
            ),
        },
        {
            "role": "user",
            "content": (
                f"Summarize the following notes strictly using the {summary_style} format:\n\n"
                f"<source_notes>\n{cleaned_notes}\n</source_notes>"
            ),
        },
    ]

    return _create_chat_completion(
        api_messages,
        temperature=0.1,
        max_completion_tokens=2048,
    )


def generate_quiz(
    topic: str,
    reference_notes: str,
    difficulty: str,
    question_type: str,
    num_questions: int,
    study_level: str,
) -> str:
    """Generate a structured practice quiz using Groq."""

    topic = topic.strip()
    reference_notes = reference_notes.strip()

    if not topic and not reference_notes:
        raise AIClientError("Please enter a topic or provide study notes.")

    if len(reference_notes) > MAX_NOTES_CHARS:
        raise AIClientError(
            f"Reference notes exceed the {MAX_NOTES_CHARS:,}-character limit."
        )

    if question_type == "Multiple choice":
        format_rules = (
            "Each question must have exactly four options. "
            "The correct_answer must exactly match one option."
        )
    elif question_type == "True / False":
        format_rules = (
            "Each question must have exactly two options: True and False. "
            "The correct_answer must be either True or False."
        )
    else:
        format_rules = (
            "Each question must be a short-answer question. "
            "Use an empty array for options. Provide a concise correct_answer."
        )

    system_prompt = f"""
You are EduAssist AI, an accurate academic quiz generator.

Learner level: {study_level}
Difficulty: {difficulty}
Question format: {question_type}

Rules:
- Generate exactly {num_questions} questions.
- Keep questions appropriate for the learner level and difficulty.
- Use the supplied reference notes as the source when provided.
- Do not invent facts or claim that information appears in notes when it does not.
- If no notes are supplied, use accurate knowledge about the requested topic.
- Make questions clear, educational, and non-repetitive.
- Provide the correct answer and a short explanation for every question.
- {format_rules}

Return ONLY valid JSON in this exact structure:
{{
  "questions": [
    {{
      "id": 1,
      "question": "Question text",
      "options": ["Option A", "Option B", "Option C", "Option D"],
      "correct_answer": "Option A",
      "explanation": "Short explanation"
    }}
  ]
}}

Do not include Markdown fences or any text outside the JSON.
"""

    user_prompt = f"""
Topic: {topic or "Use the supplied study material"}

Reference notes:
<source_notes>
{reference_notes or "No reference notes supplied."}
</source_notes>

Generate the quiz now.
"""

    return _create_chat_completion(
        [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.2,
        max_completion_tokens=4096,
    )
