Perfect — thanks for pasting the updated README and clarifying 👍
Since you’ve **switched from OpenAI → HuggingFace LLaMA**, and `config.py` is now safe, we just need to:

1️⃣ Slightly **update your README** to reflect HuggingFace + LLaMA
2️⃣ Adjust the **env section**
3️⃣ Keep `.gitignore` clean (no need to ignore `config.py` anymore)

Below is the **final polished version** of your README with those changes applied.

You can replace your current README with this 👇

---

# 🧠 SmartQuizzer

AI-powered quiz generator using **HuggingFace LLaMA models** and Streamlit.
Upload PDFs and instantly get adaptive MCQ quizzes with explanations.

---

## ✨ Features

* Upload PDF or enter a topic
* AI-generated MCQs
* Difficulty selection (easy / medium / hard / mix)
* Answer review with explanations
* Score calculation
* Concept extraction

---

## 🚀 Getting Started

### 1️⃣ Clone the repository

```bash
git clone https://github.com/CraigDaGama/Smart-Quizzer.git
cd smart_quizzer
```

### 2️⃣ Create a virtual environment

```bash
python -m venv env
source env/bin/activate   # Mac/Linux
env\Scripts\activate      # Windows
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Create `.env` file for API keys

Create a file named `.env` in the project root:

```env
HF_API_KEY=your_huggingface_api_key_here
```

---

### 5️⃣ Run the app

```bash
streamlit run app.py
```

---

## Project Structure

```
smart_quizzer/
├── __pycache__/
├── data/
├── env/
├── app.py
├── config.py
├── llm_engine.py
├── prompts.py
├── quiz_engine.py
├── text_extractor.py
├── requirements.txt
└── README.md
```

---

## File Overview

| File / Folder       | Purpose                                         |
| ------------------- | ----------------------------------------------- |
| `__pycache__/`      | Python bytecode cache                           |
| `data/`             | Stores uploaded PDFs and extracted text         |
| `env/`              | Python virtual environment                      |
| `app.py`            | Streamlit UI entry point                        |
| `config.py`         | Loads environment variables from `.env`         |
| `llm_engine.py`     | LLM interaction (question generation, concepts) |
| `prompts.py`        | Prompt templates                                |
| `quiz_engine.py`    | Quiz logic, scoring, state                      |
| `text_extractor.py` | Extracts text from PDF/TXT                      |
| `requirements.txt`  | Python dependencies                             |
| `README.md`         | Project documentation                           |

---

## Application Flow

1. User uploads a document or enters a topic.
2. `text_extractor.py` extracts text.
3. `llm_engine.py` sends content to LLaMA (via HuggingFace).
4. `llm_engine.py` extracts concepts and generates questions.
5. `quiz_engine.py` manages quiz state and scoring.
6. `app.py` renders the Streamlit UI.

---

## Security Notes

* API keys must be stored in `.env`
* Never commit `.env`
* `.gitignore` blocks secrets and virtual environments

---

## Model Used

```python
MODEL_NAME = "meta-llama/Meta-Llama-3-8B-Instruct"
```

Powered by HuggingFace Inference API.

---

## Tech Stack

* Python 3.10+
* Streamlit
* HuggingFace Inference API
* Meta LLaMA 3 (8B Instruct)
* PyPDF / pdfplumber
* python-dotenv

---



