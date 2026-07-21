<div align="center">

# 🩺 MedPilot AI
**Full-Stack Clinical Summarizer and RAG Engine**

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=flat&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat&logo=langchain&logoColor=white)](https://langchain.com/)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_Store-orange)](https://www.trychroma.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

*An advanced, premium-design AI-powered medical assistant designed to help medical students and clinicians parse, search, and quiz themselves on medical textbooks and clinical guidelines.*

[Features](#-key-features) • [Architecture](#-system-architecture) • [Getting Started](#-getting-started) • [API Providers](#-supported-llm-providers) • [Disclaimer](#-medical-disclaimer)

</div>

---

## ✨ Key Features

MedPilot AI goes beyond a simple chatbot. It is a full suite of clinical and educational tools powered by Retrieval-Augmented Generation (RAG).

- **📚 Medical RAG Database**: Upload heavy clinical textbooks or PDF guidelines. Chat with your documents and receive answers backed by exact page-number citations to prevent hallucinations.
- **🩺 Clinical Explainer**: Generate highly structured, USMLE-grade profiles on demand:
  - **Diseases**: Etiology, pathophysiology, clinical presentation, and ICD-10 codes.
  - **Drugs**: Mechanism of action, pharmacokinetics, boxed warnings, and patient counseling.
  - **Symptoms**: Differential diagnosis tables, red flag checklists, and initial workups.
- **🎴 Study Center**:
  - **Active-Recall Flashcards**: Instantly generate front-and-back study cards based on your uploaded PDFs.
  - **Licensing Quizzes**: Generate multiple-choice questions (USMLE/COMLEX style) with detailed explanations for the correct answers.
- **📝 SOAP Clinical Summarizer**: Standardize messy, unstructured practitioner notes or voice transcripts into formal SOAP (Subjective, Objective, Assessment, Plan) note formats.
- **🎙️ Browser-Based Voice Input**: Hands-free operation with direct speech-to-text recording right from your browser.

---

## 🏗 System Architecture

MedPilot AI utilizes a decoupled, high-performance microservice architecture.

```mermaid
graph LR
    A[Streamlit Frontend] -->|REST API via HTTP| B(FastAPI Backend)
    B --> C{LLM Router}
    C --> D[Gemini / OpenAI / Groq]
    C --> E[Local Ollama]
    B -->|PyPDF + Recursive Splitter| F(ChromaDB Vector Store)
    F -->|MiniLM-L6-v2 Embeddings| B
```

### Tech Stack
- **Frontend**: Streamlit, custom CSS/HTML injection, JavaScript Web Speech API.
- **Backend**: FastAPI, Uvicorn, Pydantic (strict data validation).
- **RAG Pipeline**: LangChain, ChromaDB, HuggingFace `sentence-transformers` (runs 100% locally on CPU for HIPAA compliance).

---

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have **Python 3.10+** and the modern `uv` package manager installed.

### 2. Installation & Execution
Clone the repository and run the orchestrator script. `run.py` will automatically launch both the FastAPI backend and the Streamlit frontend concurrently.

```bash
git clone https://github.com/yourusername/medpilot-ai.git
cd medpilot-ai

# Create a virtual environment and install dependencies (if not already done)
# uv pip install -r backend/requirements.txt -r frontend/requirements.txt

# Launch the application
python run.py
```

### 3. Access the Application
Once the terminal shows both servers are running, open your browser:
- **UI Interface**: [http://localhost:8501](http://localhost:8501)
- **Backend Swagger Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 🧠 Supported LLM Providers

MedPilot AI uses a Strategy/Factory pattern to route prompts, meaning you aren't locked into a single AI provider. Configure your provider instantly in the Streamlit Sidebar:

1. **Google Gemini** (Default: `gemini-2.5-flash`) - Best for massive context windows.
2. **OpenAI** (e.g., `gpt-4o-mini`) - Best for strict JSON formatting.
3. **Groq** (e.g., `llama-3.1-8b-instant`) - Best for blazing-fast LPU inference.
4. **Local Ollama** (e.g., `qwen2.5:1.5b`) - Best for 100% offline, private, zero-cost inference.

*Note: Document embedding is handled entirely locally by HuggingFace models, meaning you do not pay API costs to index massive textbooks.*

---

## 🤝 Contributing

Contributions are what make the open source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## ⚖️ Medical Disclaimer

> **WARNING:** This software is for **educational and research purposes only**. It should not be used as clinical decision support or as a replacement for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare provider.
