# Iron Lady – Internship Screening Assignment (Single Repo)

This repository contains **both tasks** required for the AI & Technology Intern (EdTech) assignment:

- `chatbot/` – A Streamlit chatbot that answers Iron Lady FAQs with an AI fallback.
- `todo_app/` – A Streamlit To‑Do Manager implementing full CRUD, plus an AI feature to auto‑generate tasks.

---

## 🧩 Tech Stack

- Python, Streamlit
- OpenAI (chat completions)
- YAML/JSON for lightweight storage

---

## 🚀 Quick Start

### 1) Prerequisites
- Python 3.9+
- Create an OpenAI API key and export it as an environment variable:
  - macOS/Linux:
    ```bash
    export OPENAI_API_KEY="sk-your-key"
    ```
  - Windows (PowerShell):
    ```powershell
    setx OPENAI_API_KEY "sk-your-key"
    ```

### 2) Install dependencies
```bash
pip install -r requirements.txt
```

### 3) Run the apps

**Chatbot (Task 1):**
```bash
streamlit run chatbot/app.py
```

**To‑Do App (Task 2):**
```bash
streamlit run todo_app/app.py
```

---

## 🧠 Task 1 – Chatbot (Iron Lady FAQs)

**Features**
- Answers common FAQs about Iron Lady leadership programs.
- Uses a lightweight keyword matcher against `chatbot/faqs.yaml`.
- Falls back to OpenAI (if the question is out of FAQ scope or ambiguous).
- Clean chat UI with session history, reset button, and source attributions.

**Files**
- `chatbot/app.py` – Streamlit app.
- `chatbot/faqs.yaml` – Editable FAQ knowledge base.

**How it works**
1. The app first tries to match the user’s question against known FAQs by keywords.
2. If it’s confident, it returns a pre‑written answer from `faqs.yaml`.
3. Otherwise, it calls OpenAI with the YAML as context and generates a helpful response.
4. Every AI answer is labeled as “AI‑generated” to keep evaluation transparent.

---

## ✅ Task 2 – To‑Do Manager (CRUD + AI)

**Features**
- Create, Read, Update, Delete tasks (with due date, priority, status).
- Local JSON storage (`todo_app/tasks.json`) – no database needed.
- AI: “Auto‑generate subtasks” from a short description (uses OpenAI).

**Files**
- `todo_app/app.py` – Streamlit app.
- `todo_app/storage.py` – JSON storage helpers.
- `todo_app/ai.py` – AI helper for subtask generation.
- `todo_app/tasks.json` – Auto‑created on first run.

---

## 🔒 Environment

The apps read the API key from `OPENAI_API_KEY`. If no key is set, the apps still run, but AI features will be disabled with a friendly warning.

---

## 📝 Notes for Reviewers

- All user data is stored locally in project files; there’s no external service or PII collection.
- The repository is structured for quick evaluation and easy extension.
