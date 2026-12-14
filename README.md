# EduAssist AI – An AI-Powered Smart Learning Assistant

An AI capstone project built with **Python** and **Streamlit**, aligned with **UN Sustainable Development Goal 4 (Quality Education)** to promote inclusive, equitable, and personalized learning.

## Project Scope (Phase 1)

This initial release establishes the clean, modular Streamlit dashboard interface and project structure:

- **Home**: Project overview, UN SDG 4 alignment metrics, interactive module cards, and capstone roadmap.
- **AI Study Assistant**: Conversational study workspace with subject and assistance-mode controls (UI ready for AI model integration).
- **Notes Summarizer**: Text paste or `.txt`/`.md` file upload workspace with deterministic text statistics and summary configuration.
- **Quiz Generator**: Configurable practice quiz builder (topic, difficulty, question format, and question count).
- **Study Resources**: Filterable directory of free, open-access educational platforms with session bookmarking and table view.

> **Note:** Phase 1 focuses strictly on the interface and local project structure. No fake AI responses or paid APIs are used. AI capabilities will be integrated step by step in upcoming phases.

## Project Structure

```text
EduAssist-AI/
├── .streamlit/
│   └── config.toml                # Educational dashboard theme and server settings
├── app_pages/
│   ├── home.py                    # Home dashboard and feature cards
│   ├── ai_study_assistant.py      # AI Study Assistant UI
│   ├── notes_summarizer.py        # Notes Summarizer UI
│   ├── quiz_generator.py          # Quiz Generator UI
│   └── study_resources.py         # Open-access SDG 4 Study Resources
├── utils/
│   ├── __init__.py
│   └── constants.py               # Shared metadata, feature cards, and resources
├── streamlit_app.py               # Main Streamlit entry point and sidebar navigation
├── requirements.txt               # Python dependencies
└── README.md                      # Project documentation
```

## Getting Started (Local Setup)

### 1. Prerequisites

- Python 3.10 or higher installed locally.

### 2. Create a Virtual Environment (Recommended)

On Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

On macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run streamlit_app.py
```

The application will open in your browser at `http://localhost:8501`.

## Planned Next Steps

1. **Phase 2**: Integrate an open/local or free-tier LLM pipeline for Notes Summarizer and Quiz Generator.
2. **Phase 3**: Connect the AI Study Assistant to provide adaptive, context-aware explanations.
3. **Phase 4**: Evaluate educational accuracy, usability, and UN SDG 4 impact.
