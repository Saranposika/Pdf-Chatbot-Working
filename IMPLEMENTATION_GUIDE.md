# Step-by-Step Implementation Guide

## Phase 1: Setup & Configuration (30 minutes)

### Step 1.1: Install Ollama
**Time: 5 minutes**

1. Download from https://ollama.ai
2. Install and run
3. Open terminal and run:
   ```bash
   ollama pull llama2
   ollama serve
   ```
4. Keep terminal open - Ollama is now running at http://localhost:11434

### Step 1.2: Clone/Setup Project
**Time: 5 minutes**

The project is already in: `/Users/saranposika/Downloads/pdf chunking/pdf-rag-chatbot`

Check it has these folders:
- `backend/` ✓
- `frontend/` ✓
- `.env` (copy from `.env.example`) 

### Step 1.3: Setup Python Environment
**Time: 10 minutes**

```bash
# Navigate to project
cd /Users/saranposika/Downloads/pdf\ chunking/pdf-rag-chatbot

# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install dependencies
pip install -r backend/requirements.txt
```

### Step 1.4: Configure API Keys
**Time: 10 minutes**

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` (use any text editor):
   ```
   OLLAMA_API_URL=http://localhost:11434
   OLLAMA_MODEL=llama2
   OPENAI_API_KEY=sk-abc123...    # Optional - get from openai.com
   GROK_API_KEY=...                # Optional - get from x.ai
   FALLBACK_PROVIDER=openai
   ```

---

## Phase 2: Local Testing (20 minutes)

### Step 2.1: Start Backend
**Time: 2 minutes**

```bash
# Make sure venv is activated
source venv/bin/activate

# Run backend
python backend/app.py

# Should show:
# Starting PDF RAG Chatbot Backend...
# Backend running on http://localhost:5000
```

### Step 2.2: Open Frontend
**Time: 1 minute**

Open in your browser: `file:///Users/saranposika/Downloads/pdf%20chunking/pdf-rag-chatbot/frontend/index.html`

Or: Right-click `frontend/index.html` → Open with Browser

### Step 2.3: Test Upload
**Time: 5 minutes**

1. Create a test PDF or use an existing one
2. Drag & drop into the upload area
3. Wait for "Processing..." to finish
4. Should show: ✓ "PDF uploaded and processed successfully"

### Step 2.4: Test Chat
**Time: 10 minutes**

1. Ask a simple question like: "What is the main topic?"
2. Backend should:
   - Try Ollama
   - If works: get response (might take 10-30 seconds)
   - If fails: try OpenAI
   - If fails: return error

3. Response should appear with source chunks on right

---

## Phase 3: Git Setup (15 minutes)

### Step 3.1: Initialize Git
**Time: 5 minutes**

```bash
cd /Users/saranposika/Downloads/pdf\ chunking/pdf-rag-chatbot

# Configure Git (first time only)
git config --global user.name "Your Name"
git config --global user.email "your.email@gmail.com"

# Initialize
git init
```

### Step 3.2: First Commit
**Time: 5 minutes**

```bash
git add .
git commit -m "Initial commit: PDF RAG Chatbot with Ollama and API fallback"
```

### Step 3.3: Push to GitHub
**Time: 5 minutes**

1. Create repository on GitHub.com:
   - New repo → Name: `pdf-rag-chatbot`
   - Don't initialize with README

2. Connect and push:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/pdf-rag-chatbot.git
   git branch -M main
   git push -u origin main
   ```

---

## Phase 4: Deployment to Vercel (30 minutes)

### Step 4.1: Prepare for Vercel
**Time: 10 minutes**

Create `vercel.json`:
```json
{
  "version": 2,
  "public": false,
  "buildCommand": "pip install -r requirements.txt",
  "framework": "python"
}
```

Update `frontend/script.js` line 7:
```javascript
// FROM:
const API_BASE_URL = 'http://localhost:5000/api';

// TO:
const API_BASE_URL = 'https://YOUR_VERCEL_URL/api';
```

### Step 4.2: Deploy
**Time: 20 minutes**

1. Go to vercel.com
2. Login with GitHub
3. Click "New Project"
4. Select `pdf-rag-chatbot` repository
5. Add environment variables from `.env`
6. Click "Deploy"
7. Wait for deployment (2-5 minutes)
8. Get your URL: `https://xxx.vercel.app`

### Step 4.3: Update & Redeploy
**Time: 5 minutes**

```bash
# Update script.js with your Vercel URL
# Commit
git add frontend/script.js
git commit -m "Update API URL for production"
git push
```

Vercel auto-deploys!

---

## Phase 5: Customization (Optional)

### Change Colors
Edit `frontend/styles.css`:
```css
:root {
    --primary-color: #2563eb;  /* Change this */
    --secondary-color: #7c3aed; /* And this */
}
```

### Change System Prompt
Edit `backend/rag_engine.py` in `generate_rag_prompt()` method:
```python
prompt = f"""You are a [YOUR CUSTOM ROLE].
...your instructions here...
Question: {query}"""
```

### Change Chunk Size
Edit `backend/config.py`:
```python
CHUNK_SIZE = 1000  # Bigger = fewer chunks
CHUNK_OVERLAP = 200
TOP_K_CHUNKS = 10
```

### Use Different LLM Model
Edit `.env`:
```
OLLAMA_MODEL=mistral  # or: neural-chat, zephyr, etc.
```

---

## Troubleshooting Checklist

### Backend won't start
- [ ] Is Ollama running? `ollama serve`
- [ ] Is port 5000 free?
- [ ] Is venv activated?
- [ ] Are dependencies installed? `pip install -r requirements.txt`

### Frontend can't upload PDF
- [ ] Is backend running on http://localhost:5000?
- [ ] Is PDF file valid?
- [ ] Is file size < 50MB?
- [ ] Check browser console (F12) for errors

### LLM not responding
- [ ] If using Ollama: is it running?
- [ ] If using OpenAI: is API key valid?
- [ ] Check backend terminal for errors
- [ ] Try a different LLM in `.env`

### Git push fails
- [ ] Did you create GitHub repo first?
- [ ] Is remote URL correct?
- [ ] Are you on `main` branch? `git branch`

### Vercel deploy fails
- [ ] Check build logs in Vercel dashboard
- [ ] Are environment variables set?
- [ ] Is `vercel.json` valid JSON?
- [ ] Are all requirements in `requirements.txt`?

---

## Testing Checklist

- [ ] Local upload works
- [ ] Chat generates response from Ollama
- [ ] Falls back to OpenAI if Ollama fails
- [ ] Sources display correctly
- [ ] Can upload different PDFs
- [ ] Can reset and upload new PDF
- [ ] Code is pushed to GitHub
- [ ] Deployed URL works
- [ ] All environment variables set
- [ ] API keys are secure (not in code)

---

## Quick Commands

```bash
# Start Ollama (Terminal 1)
ollama serve

# Start Backend (Terminal 2)
source venv/bin/activate
python backend/app.py

# Open Frontend (Browser)
open frontend/index.html

# Git commit
git add .
git commit -m "Your message"
git push

# Check status
git status
git log --oneline
```

---

## Support Resources

- **SETUP.md** - Detailed setup
- **API_KEYS.md** - Getting API keys
- **GIT_GUIDE.md** - Git workflow
- **ARCHITECTURE.md** - How it works
- **QUICK_REFERENCE.md** - Handy reference

---

## Success Indicators

✅ Backend starts without errors
✅ Frontend loads in browser
✅ Can upload PDF successfully
✅ Can ask questions and get answers
✅ Sources display with relevance scores
✅ Works with local Ollama
✅ Works with OpenAI fallback
✅ Code is on GitHub
✅ Deployed to Vercel
✅ Production URL works

---

If you get stuck:
1. Check the relevant guide (SETUP, API_KEYS, etc.)
2. Look at error messages in browser console (F12)
3. Look at backend terminal output
4. Re-read ARCHITECTURE.md to understand flow
5. Restart everything and try again

Good luck! 🚀
