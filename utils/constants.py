"""Shared constants, metadata, and curated study resources for EduAssist AI."""

APP_NAME = "EduAssist AI"
APP_TAGLINE = "An AI-Powered Smart Learning Assistant"
SDG_LABEL = "UN SDG 4: Quality Education"

STUDY_LEVELS = [
    "High School",
    "Undergraduate",
    "Self-Paced Learner",
]

FEATURE_CARDS = [
    {
        "title": "AI Study Assistant",
        "icon": ":material/smart_toy:",
        "badge": "Module 1",
        "badge_color": "blue",
        "description": (
            "Interactive conversational workspace for asking study questions, "
            "exploring difficult concepts, and planning revision sessions."
        ),
        "page_path": "app_pages/ai_study_assistant.py",
        "button_label": "Open Study Assistant",
    },
    {
        "title": "Notes Summarizer",
        "icon": ":material/summarize:",
        "badge": "Module 2",
        "badge_color": "green",
        "description": (
            "Paste lecture notes or upload plain-text study files to organize "
            "key takeaways, bullet summaries, and core definitions."
        ),
        "page_path": "app_pages/notes_summarizer.py",
        "button_label": "Open Notes Summarizer",
    },
    {
        "title": "Quiz Generator",
        "icon": ":material/quiz:",
        "badge": "Module 3",
        "badge_color": "violet",
        "description": (
            "Configure practice quizzes by topic, difficulty level, and "
            "question format to test understanding and track readiness."
        ),
        "page_path": "app_pages/quiz_generator.py",
        "button_label": "Open Quiz Generator",
    },
    {
        "title": "Study Resources",
        "icon": ":material/menu_book:",
        "badge": "Open Access",
        "badge_color": "orange",
        "description": (
            "Browse curated, free open-access textbooks, interactive labs, "
            "and courses supporting inclusive UN SDG 4 learning."
        ),
        "page_path": "app_pages/study_resources.py",
        "button_label": "Explore Resources",
    },
]

ROADMAP_PHASES = [
    {
        "phase": "Phase 1: UI & Project Structure",
        "status": "Completed",
        "color": "green",
        "details": "Multipage Streamlit dashboard, navigation, theming, and modular page layouts.",
    },
    {
        "phase": "Phase 2: Notes Summarizer & Quiz Engine",
        "status": "Planned",
        "color": "blue",
        "details": "Connect an open/local or free-tier LLM pipeline for note condensation and quiz generation.",
    },
    {
        "phase": "Phase 3: Conversational Study Assistant",
        "status": "Planned",
        "color": "violet",
        "details": "Add context-aware Q&A, step-by-step tutoring prompts, and adaptive study guidance.",
    },
    {
        "phase": "Phase 4: Evaluation & Capstone Demo",
        "status": "Planned",
        "color": "orange",
        "details": "Evaluate response quality, accessibility, and SDG 4 impact metrics.",
    },
]
    
STUDY_RESOURCES = [
    # UN SDG 4 and general learning
    {
        "Title": "UNESCO SDG 4 – Quality Education",
        "Category": "UN SDG 4",
        "Format": "Policy & Learning Hub",
        "Access": "Free & Open",
        "Description": "Official UN Sustainable Development Goal 4 targets, indicators, and global education initiatives.",
        "URL": "https://sdgs.un.org/goals/goal4",
    },
    {
        "Title": "OpenStax Peer-Reviewed Textbooks",
        "Category": "Open Textbooks",
        "Format": "Textbooks (PDF / Web)",
        "Access": "Free & Open",
        "Description": "Free, peer-reviewed college and high school textbooks across math, science, and humanities.",
        "URL": "https://openstax.org/",
    },
    {
        "Title": "Khan Academy",
        "Category": "STEM",
        "Format": "Interactive Lessons",
        "Access": "Free & Open",
        "Description": "Self-paced lessons and exercises covering mathematics, science, computing, and economics.",
        "URL": "https://www.khanacademy.org/",
    },
    {
        "Title": "PhET Interactive Simulations",
        "Category": "STEM",
        "Format": "Interactive Labs",
        "Access": "Free & Open",
        "Description": "Interactive physics, chemistry, biology, and mathematics simulations.",
        "URL": "https://phet.colorado.edu/",
    },
    {
        "Title": "Project Gutenberg",
        "Category": "Language & Writing",
        "Format": "Public Domain eBooks",
        "Access": "Free & Open",
        "Description": "A large collection of free public-domain eBooks for literature and general learning.",
        "URL": "https://www.gutenberg.org/",
    },
    {
        "Title": "Purdue Online Writing Lab (OWL)",
        "Category": "Language & Writing",
        "Format": "Writing Guides",
        "Access": "Free & Open",
        "Description": "Guides for academic writing, research citations, grammar, and referencing.",
        "URL": "https://owl.purdue.edu/",
    },
    {
        "Title": "MIT OpenCourseWare",
        "Category": "Computer Science & AI",
        "Format": "University Courses",
        "Access": "Free & Open",
        "Description": "Open university course materials, lecture notes, assignments, and exams.",
        "URL": "https://ocw.mit.edu/",
    },
    {
        "Title": "freeCodeCamp Curriculum",
        "Category": "Computer Science & AI",
        "Format": "Hands-on Coding",
        "Access": "Free & Open",
        "Description": "Practical programming, web development, Python, and data analysis learning paths.",
        "URL": "https://www.freecodecamp.org/",
    },

    # Programming and Python
    {
        "Title": "Python Official Documentation",
        "Category": "Programming & Python",
        "Format": "Documentation & Tutorials",
        "Access": "Free & Open",
        "Description": "Official Python tutorial, language reference, and standard library documentation.",
        "URL": "https://docs.python.org/3/",
    },
    {
        "Title": "CS50 Introduction to Computer Science",
        "Category": "Programming & Python",
        "Format": "University Course",
        "Access": "Free & Open",
        "Description": "Harvard's introductory computer science course covering programming and problem-solving.",
        "URL": "https://cs50.harvard.edu/x/",
    },
    {
        "Title": "CS50 Python",
        "Category": "Programming & Python",
        "Format": "Python Course",
        "Access": "Free & Open",
        "Description": "Harvard's introduction to Python programming, with practical exercises and projects.",
        "URL": "https://cs50.harvard.edu/python/",
    },
    {
        "Title": "Programiz",
        "Category": "Programming & Python",
        "Format": "Interactive Tutorials",
        "Access": "Free Learning Content",
        "Description": "Beginner-friendly tutorials and examples for Python, C, Java, and other programming languages.",
        "URL": "https://www.programiz.com/",
    },
    {
        "Title": "The Odin Project",
        "Category": "Programming & Python",
        "Format": "Project-Based Curriculum",
        "Access": "Free & Open",
        "Description": "Open-source web development curriculum with practical projects and exercises.",
        "URL": "https://www.theodinproject.com/",
    },
    {
        "Title": "Exercism",
        "Category": "Programming & Python",
        "Format": "Coding Practice",
        "Access": "Free & Open",
        "Description": "Programming exercises and community feedback across many programming languages.",
        "URL": "https://exercism.org/",
    },

    # AI and Machine Learning
    {
        "Title": "Google Machine Learning Crash Course",
        "Category": "Computer Science & AI",
        "Format": "Interactive ML Course",
        "Access": "Free & Open",
        "Description": "Practical introduction to machine learning concepts, models, and exercises.",
        "URL": "https://developers.google.com/machine-learning/crash-course",
    },
    {
        "Title": "Kaggle Learn",
        "Category": "Computer Science & AI",
        "Format": "Hands-on Micro-Courses",
        "Access": "Free & Open",
        "Description": "Practical short courses in Python, machine learning, pandas, data visualization, and SQL.",
        "URL": "https://www.kaggle.com/learn",
    },
    {
        "Title": "Hugging Face Learn",
        "Category": "Computer Science & AI",
        "Format": "AI Tutorials & Courses",
        "Access": "Free Learning Content",
        "Description": "Learn natural language processing, transformers, large language models, and machine learning tools.",
        "URL": "https://huggingface.co/learn",
    },
    {
        "Title": "fast.ai Practical Deep Learning",
        "Category": "Computer Science & AI",
        "Format": "Practical AI Course",
        "Access": "Free & Open",
        "Description": "Hands-on deep learning lessons using practical coding examples.",
        "URL": "https://course.fast.ai/",
    },
    {
        "Title": "Scikit-learn MOOC",
        "Category": "Computer Science & AI",
        "Format": "Machine Learning Course",
        "Access": "Free & Open",
        "Description": "Self-paced machine learning course using Python and scikit-learn.",
        "URL": "https://inria.github.io/scikit-learn-mooc/",
    },
    {
        "Title": "PyTorch Tutorials",
        "Category": "Computer Science & AI",
        "Format": "Framework Tutorials",
        "Access": "Free & Open",
        "Description": "Official tutorials for tensors, neural networks, deep learning, and model training.",
        "URL": "https://pytorch.org/tutorials/",
    },

    # Data Science and databases
    {
        "Title": "NPTEL",
        "Category": "Data Science & Analytics",
        "Format": "University Courses",
        "Access": "Free Learning; Paid Optional Certificate",
        "Description": "IIT and IISc courses across data science, programming, engineering, and technology.",
        "URL": "https://nptel.ac.in/",
    },
    {
        "Title": "SWAYAM",
        "Category": "Data Science & Analytics",
        "Format": "Online Courses",
        "Access": "Free Learning; Paid Optional Certificate",
        "Description": "Government-supported online courses from Indian universities and institutions.",
        "URL": "https://swayam.gov.in/",
    },
    {
        "Title": "SQLBolt",
        "Category": "Data Science & Analytics",
        "Format": "Interactive SQL Lessons",
        "Access": "Free & Open",
        "Description": "Interactive lessons and exercises for learning SQL queries and database basics.",
        "URL": "https://sqlbolt.com/",
    },
    {
        "Title": "R for Data Science",
        "Category": "Data Science & Analytics",
        "Format": "Online Textbook",
        "Access": "Free & Open",
        "Description": "Learn data import, transformation, visualization, and communication using R.",
        "URL": "https://r4ds.hadley.nz/",
    },
    {
        "Title": "Microsoft Learn",
        "Category": "Data Science & Analytics",
        "Format": "Learning Paths",
        "Access": "Free Learning Content",
        "Description": "Official learning paths for data analytics, Power BI, cloud, and AI technologies.",
        "URL": "https://learn.microsoft.com/training/",
    },

    # Mathematics and science
    {
        "Title": "3Blue1Brown",
        "Category": "Mathematics",
        "Format": "Visual Lessons",
        "Access": "Free & Open",
        "Description": "Visual explanations of linear algebra, calculus, probability, and other mathematical concepts.",
        "URL": "https://www.3blue1brown.com/",
    },
    {
        "Title": "Paul's Online Math Notes",
        "Category": "Mathematics",
        "Format": "Study Notes & Practice",
        "Access": "Free & Open",
        "Description": "Notes, examples, and practice problems covering algebra, calculus, and differential equations.",
        "URL": "https://tutorial.math.lamar.edu/",
    },
    {
        "Title": "Desmos",
        "Category": "Mathematics",
        "Format": "Interactive Graphing Tools",
        "Access": "Free & Open",
        "Description": "Online graphing calculators and interactive mathematical activities.",
        "URL": "https://www.desmos.com/",
    },
    {
        "Title": "Waterloo CEMC Courseware",
        "Category": "Mathematics",
        "Format": "Interactive Lessons",
        "Access": "Free & Open",
        "Description": "Free mathematics and computer science lessons, activities, and practice exercises.",
        "URL": "https://cemc.uwaterloo.ca/resources/courseware",
    },
]