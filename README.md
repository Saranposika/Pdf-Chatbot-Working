# PDF RAG Chatbot

A beginner-friendly PDF Retrieval-Augmented Generation application with a local Ollama LLM and Grok fallback. Upload a PDF, split it into semantic chunks, store them in ChromaDB, ask questions, and receive answers grounded only in your document.

## Features
- Upload PDF files
- Extract PDF text page by page
- Intelligent chunking with paragraphs and sentence boundaries
- Vector storage with ChromaDB
- Local LLM support via Ollama (llama3.2)
- Grok API fallback when Ollama is unavailable
- Simple professional frontend with answer and citations
- GitHub ready
- Vercel ready for frontend deployment

## Project Structure
```
pdf-rag-chatbot/
├── backend/
│   ├── __init__.py
│   ├── app.py
│   ├── config.py
│   ├── pdf_processor.py
│   ├── chunker.py
│   ├── vector_store.py
│   ├── llm_handler.py
│   ├── uploads/
│   └── database/
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
└── vercel.json
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/pdf-rag-chatbot.git
cd pdf-rag-chatbot
```

2. Create a Python virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Copy the environment template:
```bash
cp .env.example .env
```

5. Add your Grok API key to `.env`:
```bash
GROK_API_KEY=your_grok_api_key_here
```

## Ollama Setup

1. Install Ollama from https://ollama.ai
2. Pull the llama3.2 model:
```bash
ollama pull llama3.2
```
3. Start the Ollama server:
```bash
ollama serve
```
4. Confirm Ollama is running at `http://localhost:11434`

## Running Locally

Start the backend server:
```bash
uvicorn backend.app:app --reload
```

Open `frontend/index.html` in your browser.

> If your browser blocks local file fetches, use a local static server:
> `python3 -m http.server 5500` from the project root and visit `http://localhost:5500/frontend/`

## GitHub

Initialize Git and push:
```bash
git init
git add .
git commit -m "Initial PDF RAG Chatbot"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/pdf-rag-chatbot.git
git push -u origin main
```

## Deployment

The frontend can be deployed to Vercel as a static site. The backend requires a separate Python host if you want Ollama support.

## Vercel

1. Create a new project on Vercel
2. Connect your GitHub repo
3. Use `vercel.json` and deploy

## Notes
- Ollama is local and may not be available on Vercel.
- Grok fallback works only with a valid API key.
