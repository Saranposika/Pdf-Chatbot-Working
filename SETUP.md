# Complete Setup Guide

## 🚀 Quick Start (5 minutes)

### Step 1: Install Ollama (Local LLM)

**Mac:**
```bash
# Download and install Ollama
# Go to: https://ollama.ai
# Or use Homebrew:
brew install ollama
```

**Windows/Linux:**
- Download from https://ollama.ai

### Step 2: Pull a Model

Open terminal and run:
```bash
# Download Ollama
ollama pull llama2

# Or download faster, smaller model:
ollama pull mistral

# Start Ollama (it will run in background)
ollama serve
```

**Keep this terminal running!** Ollama will be available at `http://localhost:11434`

### Step 3: Setup Python Backend

Open a **new terminal** and navigate to project:

```bash
# Navigate to your project
cd /Users/saranposika/Downloads/pdf\ chunking/pdf-rag-chatbot

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# Mac/Linux:
source venv/bin/activate
# Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r backend/requirements.txt
```

### Step 4: Configure API Keys

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Edit `.env` file:
```
OLLAMA_API_URL=http://localhost:11434
OLLAMA_MODEL=llama2
OPENAI_API_KEY=sk-your_key_here    # Get from openai.com (optional)
GROK_API_KEY=your_key_here         # Get from x.ai (optional)
FALLBACK_PROVIDER=openai
```

### Step 5: Run Backend

In the same terminal (with venv activated):

```bash
python backend/app.py
```

You should see:
```
Starting PDF RAG Chatbot Backend...
Ollama URL: http://localhost:11434
Ollama Model: llama2
Fallback Provider: openai

Backend running on http://localhost:5000
```

### Step 6: Open Frontend

Open `frontend/index.html` in your browser. You can do this by:

**Option 1:** Double-click the file in finder
**Option 2:** Right-click → Open with → Browser
**Option 3:** Use terminal:
```bash
open frontend/index.html   # Mac
# or
xdg-open frontend/index.html  # Linux
# or
start frontend/index.html  # Windows
```

### Step 7: Test It!

1. Upload a PDF
2. Ask a question
3. Get an answer!

---

## 📚 Detailed Setup

### Getting API Keys

#### OpenAI API Key

1. Go to https://platform.openai.com
2. Sign up / Log in
3. Go to "API keys" section
4. Click "Create new secret key"
5. Copy the key
6. Add to `.env`: `OPENAI_API_KEY=sk-...`

**Cost:** ~$0.02 per question (uses gpt-3.5-turbo)

#### Grok API Key

1. Go to https://x.ai
2. Sign up / Log in
3. Get your API key from settings
4. Add to `.env`: `GROK_API_KEY=...`

**Cost:** Similar to OpenAI

### Troubleshooting

#### "Connection refused" when starting backend
- Make sure Ollama is running: `ollama serve` in another terminal
- Check OLLAMA_API_URL in `.env`

#### Backend won't start
```bash
# Make sure you're in venv
source venv/bin/activate  # Mac/Linux

# Reinstall requirements
pip install -r backend/requirements.txt --force-reinstall
```

#### Frontend can't connect to backend
- Make sure backend is running on `http://localhost:5000`
- Check browser console for errors (F12)
- Verify CORS is enabled (it should be by default)

#### Ollama model is too slow
- Try smaller model: `ollama pull mistral` (faster, less accurate)
- Or switch to OpenAI in `.env`

---

## 📁 Project Structure Explained

```
pdf-rag-chatbot/
├── backend/
│   ├── uploads/              # PDFs you upload
│   ├── app.py                # Main Flask server
│   ├── pdf_processor.py      # Splits PDFs into chunks
│   ├── embeddings.py         # Converts text to vectors
│   ├── rag_engine.py         # Finds relevant chunks
│   ├── llm_handler.py        # Talks to LLMs
│   ├── config.py             # Configuration
│   └── requirements.txt      # Python packages
│
├── frontend/
│   ├── index.html            # The webpage
│   ├── styles.css            # Styling
│   └── script.js             # JavaScript logic
│
├── .env                      # Your API keys (don't commit!)
├── .env.example              # Template for .env
├── .gitignore               # What to ignore in Git
└── README.md                # Main documentation
```

---

## How It Works

### PDF Upload Flow
1. **User** uploads PDF via UI
2. **Frontend** sends file to backend (`/api/upload`)
3. **Backend** reads PDF and extracts text
4. **PDF Processor** splits text into chunks (~500 chars each)
5. **Embeddings** creates vectors for each chunk
6. **RAG Engine** stores chunks and embeddings

### Question Answering Flow
1. **User** asks question via chat
2. **Frontend** sends question to backend (`/api/chat`)
3. **Backend** converts question to vector
4. **RAG Engine** finds 5 most similar chunks
5. **LLM Handler** tries:
   - Ollama (local) → Fast, free, but might be inaccurate
   - OpenAI (fallback) → Slower, costs money, very accurate
   - Grok (fallback) → Alternative to OpenAI
6. **Answer** sent back with sources
7. **Frontend** displays answer + relevant chunks

---

## Advanced: Using Different Models

### Local Models (Free)

Available models at https://ollama.ai/library

```bash
# Fastest (good for quick responses)
ollama pull mistral

# Most accurate (slower)
ollama pull llama2

# Specialized for code
ollama pull codellama
```

Change in `.env`:
```
OLLAMA_MODEL=mistral
```

### Environment Variable Explanation

| Variable | Purpose |
|----------|---------|
| `OLLAMA_API_URL` | Where Ollama is running |
| `OLLAMA_MODEL` | Which Ollama model to use |
| `OPENAI_API_KEY` | OpenAI API key for fallback |
| `GROK_API_KEY` | Grok API key for fallback |
| `FALLBACK_PROVIDER` | Try "openai" or "grok" first when Ollama fails |

---

## Next Steps

After getting it working:

1. **Customize it:**
   - Change colors in `frontend/styles.css`
   - Modify system prompt in `backend/rag_engine.py`
   - Adjust chunk size in `backend/config.py`

2. **Deploy it:** Follow `DEPLOYMENT.md` for Vercel

3. **Share it:** Share your GitHub repo or deployed URL

---

## Support

If you get stuck:

1. Check the browser console (F12) for errors
2. Check backend terminal for Python errors
3. Make sure Ollama is running: `ollama serve`
4. Make sure `.env` file exists and has API keys
5. Restart everything and try again

Good luck! 🚀
