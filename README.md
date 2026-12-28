# EduPilot AI

An AI-powered educational assistant designed to help students
with course information, career guidance and personalized
learning recommendations.

## Project Overview

EduPilot AI integrates Large Language Models (LLMs) with
document processing and aims to provide context-aware
educational assistance using Retrieval-Augmented Generation
(RAG) and Agentic AI.

## Implemented Features

- Gemini LLM integration
- Interactive command-line chatbot
- System prompt engineering
- Environment-based API key management
- Exception handling
- PDF text extraction
- Text chunking with overlap
- Chunk metadata preservation

## Planned Features

- LangChain integration
- Vector embeddings
- Vector database integration
- Retrieval-Augmented Generation
- AI agents and tool calling
- Conversation memory
- FastAPI backend
- React frontend

## Technology Stack

- Python
- Google Gemini API
- PyPDF
- Python-dotenv

## Installation

Clone the repository:

```bash
git clone https://github.com/vipinpanwar6767/EduPilot-AI.git
cd EduPilot-AI
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Create a .env file in the project root:

```env
GEMINI_API_KEY=your_api_key
```

Run the chatbot:

```bash
python backend/main.py
```

## Project Status

Under active development.
