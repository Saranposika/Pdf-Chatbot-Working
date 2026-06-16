# Vercel Quick Start - 5 Minutes

## The Fastest Way to Deploy

### Step 1: Push to GitHub (1 min)
```bash
cd pdf-rag-chatbot
git add .
git commit -m "Ready for Vercel"
git push origin main
```

### Step 2: Go to Vercel (1 min)
1. Visit https://vercel.com
2. Sign in with GitHub
3. Click "Add New..." → "Project"

### Step 3: Import Repo (1 min)
1. Find your `pdf-rag-chatbot` repo
2. Click "Import"
3. Framework: Select "Other"
4. Click "Deploy"

### Step 4: Add Environment Variables (2 min)
While deploying, in Settings → Environment Variables, add:

```
OLLAMA_API_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2
GROK_API_KEY=your_key_here
FALLBACK_PROVIDER=grok
MAX_FILE_SIZE=10485760
CHUNK_SIZE=500
CHUNK_OVERLAP=100
TOP_K=3
```

### Step 5: Wait & Test (varies)
- Wait 2-5 minutes for deployment
- Visit your project URL
- Upload a PDF and ask a question

## Done! 🎉

Your app is now live at: `https://your-project.vercel.app`

---

## What Got Deployed?

- **Frontend** (`frontend/`) → Static site
- **Backend** (`api/index.py`) → Serverless API
- **Auto-updates** → Every time you push to GitHub

## Need Help?

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.
