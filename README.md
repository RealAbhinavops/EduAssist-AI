# EduAssist AI – AI-Powered Smart Learning Assistant

An AI-powered learning platform built with **Python, Streamlit, and Groq API**, aligned with **UN Sustainable Development Goal 4 (Quality Education)**. EduAssist AI helps students understand academic topics, summarize study notes, generate practice quizzes, and discover free educational resources.

## Features

## Application Preview
![EduAssist AI Home Dashboard](screenshots/home.png)

### 1. AI Study Assistant
- Ask academic questions and receive AI-generated explanations.
- Select subjects and assistance modes.
- Get conversational learning support powered by the Groq API.

### 2. Notes Summarizer
- Paste study notes or upload `.txt` and `.md` files.
- Generate short summaries and detailed summaries.
- Extract important key points from study material.

### 3. Quiz Generator
- Generate quizzes based on a chosen topic.
- Configure difficulty, question format, and question count.
- Submit answers and receive scores and answer explanations.

### 4. Study Resources
- Browse free and open-access educational resources.
- Search and filter resources by category.
- Switch between card and table views.
- Bookmark useful learning resources.

### 5. Interactive Dashboard
- Dedicated pages for each learning module.
- Sidebar navigation.
- Clean interface with a consistent educational theme.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application and interface |
| Groq API | AI-powered learning features |
| Groq LLM (`openai/gpt-oss-20b`) | Language model |
| Python libraries | Text processing and application logic |

## Project Structure

```text
EduAssist-AI/
│
├── .streamlit/
│   └── config.toml
│
├── app_pages/
│   ├── home.py
│   ├── ai_study_assistant.py
│   ├── notes_summarizer.py
│   ├── quiz_generator.py
│   └── study_resources.py
│
├── utils/
│   ├── __init__.py
│   ├── ai_client.py
│   └── constants.py
│
├── streamlit_app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10 or higher
- Git
- A Groq API key

### 1. Clone the Repository

```bash
git clone https://github.com/RealAbhinavops/EduAssist-AI.git
cd EduAssist-AI
```

### 2. Create a Virtual Environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the Groq API Key

Create a folder named `.streamlit` if it does not already exist.

Inside it, create a file named `secrets.toml`:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

Replace the placeholder with your own Groq API key.

**Important:** Never upload `secrets.toml` or expose your API key publicly. It is excluded through `.gitignore`.

### 5. Run the Application

```bash
python -m streamlit run streamlit_app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```
## 🚀 Live Demo

[Open EduAssist AI](https://eduassist-ai-hskpxcnv8tpbb7xq5ywxpq.streamlit.app/)
## Future Improvements

- PDF document upload and text extraction.
- Document-based question answering using Retrieval-Augmented Generation (RAG).
- Student performance tracking and analytics.
- Personalized study plans and learning recommendations.
- Improved testing and AI response evaluation.

## UN Sustainable Development Goal 4

EduAssist AI supports **SDG 4 – Quality Education** by providing accessible learning assistance, study tools, practice assessments, and links to free educational resources.

## Author

**Abhinav Sharma**

- GitHub: [RealAbhinavops](https://github.com/RealAbhinavops)

---

*Built as an AI capstone project focused on making learning more accessible and interactive.*
