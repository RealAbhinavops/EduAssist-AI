
"""AI-powered Quiz Generator for EduAssist AI."""

import json
import streamlit as st

from utils.ai_client import generate_quiz, AIClientError

st.title(":material/quiz: Quiz Generator")
st.caption(
    "Generate customized practice quizzes using AI."
)

if "quiz_data" not in st.session_state:
    st.session_state.quiz_data = None

if "quiz_result" not in st.session_state:
    st.session_state.quiz_result = None

col_config, col_preview = st.columns(2)

with col_config:
    with st.form("quiz_config_form", border=True):
        st.subheader("Quiz configuration")

        topic = st.text_input(
            "Study topic",
            placeholder="e.g., Photosynthesis, Python functions",
        )

        reference_notes = st.text_area(
            "Optional study material",
            height=150,
            placeholder="Paste your study notes here...",
        )

        difficulty = st.segmented_control(
            "Difficulty level",
            ["Beginner", "Intermediate", "Advanced"],
            default="Intermediate",
        )

        question_type = st.selectbox(
            "Question format",
            ["Multiple choice", "True / False", "Short answer"],
        )

        num_questions = st.slider(
            "Number of questions",
            min_value=3,
            max_value=10,
            value=5,
        )

        submitted = st.form_submit_button(
            "Generate quiz",
            type="primary",
            icon=":material/quiz:",
            width="stretch",
        )

    if submitted:
        if not topic.strip() and not reference_notes.strip():
            st.error("Please enter a topic or paste study material.")
        else:
            st.session_state.quiz_data = None
            st.session_state.quiz_result = None

            with st.spinner("Generating your quiz with AI..."):
                try:
                    response = generate_quiz(
                        topic=topic,
                        reference_notes=reference_notes,
                        difficulty=difficulty or "Intermediate",
                        question_type=question_type,
                        num_questions=num_questions,
                        study_level=st.session_state.get(
                            "study_level", "Undergraduate"
                        ),
                    )

                    quiz_data = json.loads(response)

                    questions = quiz_data.get("questions")

                    if not isinstance(questions, list):
                        raise ValueError("The AI response has an invalid question list.")

                    if len(questions) != num_questions:
                        raise ValueError(
                            f"Expected {num_questions} questions, "
                            f"but received {len(questions)}."
                        )

                    for index, question in enumerate(questions):
                        if not all(
                            key in question
                            for key in (
                                "question",
                                "options",
                                "correct_answer",
                                "explanation",
                            )
                        ):
                            raise ValueError(
                                f"Question {index + 1} is incomplete."
                            )

                    st.session_state.quiz_data = {
                        "questions": questions,
                        "question_type": question_type,
                    }

                except (AIClientError, json.JSONDecodeError, ValueError) as exc:
                    st.error(f"Could not generate the quiz: {exc}")
                except Exception:
                    st.error(
                        "An unexpected error occurred. Please try again."
                    )

with col_preview:
    st.subheader("Your practice quiz")

    quiz_data = st.session_state.quiz_data

    if not quiz_data:
        st.info(
            "Configure your quiz on the left and click Generate quiz. "
            "Your AI-generated questions will appear here."
        )
    else:
        questions = quiz_data["questions"]
        current_type = quiz_data["question_type"]

        st.success(f"Your quiz is ready! {len(questions)} questions generated.")

        with st.form("quiz_answers_form"):
            for index, question in enumerate(questions):
                st.markdown(f"**Question {index + 1}. {question['question']}**")

                options = question.get("options", [])

                if current_type == "Multiple choice":
                    answer = st.radio(
                        "Choose your answer:",
                        options,
                        key=f"quiz_answer_{index}",
                        index=None,
                    )
                elif current_type == "True / False":
                    answer = st.radio(
                        "Choose your answer:",
                        ["True", "False"],
                        key=f"quiz_answer_{index}",
                        index=None,
                    )
                else:
                    answer = st.text_input(
                        "Your answer:",
                        key=f"quiz_answer_{index}",
                    )

                st.divider()

            check_answers = st.form_submit_button(
                "Submit answers",
                type="primary",
                width="stretch",
            )

        if check_answers:
            score = 0
            results = []

            for index, question in enumerate(questions):
                user_answer = st.session_state.get(
                    f"quiz_answer_{index}", ""
                )

                correct_answer = str(
                    question["correct_answer"]
                ).strip()

                if current_type == "Short answer":
                    is_correct = (
                        str(user_answer).strip().casefold()
                        == correct_answer.casefold()
                    )
                else:
                    is_correct = (
                        str(user_answer).strip().casefold()
                        == correct_answer.casefold()
                    )

                if is_correct:
                    score += 1

                results.append({
                    "question": question["question"],
                    "user_answer": user_answer or "Not answered",
                    "correct_answer": correct_answer,
                    "explanation": question["explanation"],
                    "is_correct": is_correct,
                })

            st.session_state.quiz_result = {
                "score": score,
                "total": len(questions),
                "results": results,
            }

        result = st.session_state.quiz_result

        if result:
            st.divider()
            st.subheader("Your results")

            score = result["score"]
            total = result["total"]

            st.metric("Your score", f"{score} / {total}")
            st.progress(score / total if total else 0)

            if score == total:
                st.success("Excellent! You answered every question correctly.")
            elif score >= total / 2:
                st.info("Good effort! Review the explanations to improve.")
            else:
                st.warning("Keep practising. Review the correct answers below.")

            for index, item in enumerate(result["results"]):
                st.markdown(f"**Question {index + 1}: {item['question']}**")

                if item["is_correct"]:
                    st.success("Correct!")
                else:
                    st.error("Incorrect")

                st.write(f"Your answer: {item['user_answer']}")
                st.write(f"Correct answer: {item['correct_answer']}")
                st.caption(f"Explanation: {item['explanation']}")
                st.divider()
