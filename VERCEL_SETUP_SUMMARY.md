# Vercel Deployment - Setup Summary

## What Has Been Configured for Vercel

### ✅ Files Created/Modified

#### 1. **api/index.py** (NEW)
- FastAPI application handler for Vercel serverless functions
- All backend endpoints moved to `/api/` prefix
- CORS headers configured for cross-origin requests
- Auto-creates upload directory if needed

#### 2. **vercel.json** (UPDATED)
- Version 2 configuration
- Python builder for serverless backend
- Static file serving for frontend
- Route rules for API and static assets
- CORS headers configured

#### 3. **frontend/script.js** (UPDATED)
- Dynamic API URL detection
- Uses `/api/` on Vercel, `http://localhost:8000` locally
- All fetch calls updated to use dynamic URL

#### 4. **Deployment Guides** (NEW)
- `DEPLOYMENT.md` - Comprehensive deployment guide
- `VERCEL_QUICK_START.md` - 5-minute quick start
- `VERCEL_DEPLOYMENT_CHECKLIST.md` - Step-by-step checklist

#### 5. **.vercelignore** (NEW)
- Excludes unnecessary files from deployment
- Prevents secrets from being uploaded

---

## Architecture Overview

```
Vercel Deployment:
├── Frontend (Static)
│   ├── index.html
│   ├── script.js (dynamic API URL detection)
│   └── styles
│
└── Backend (Serverless)
    ├── api/index.py (FastAPI handler)
    └── backend/ (modules)
        ├── pdf_processor.py
        ├── chunker.py
        ├── vector_store.py
        ├── llm_handler.py
        └── config.py
```

---

## Deployment Steps

### Option 1: Manual GitHub Integration (Recommended)

1. **Commit changes**
   ```bash
   git add .
   git commit -m "Configure for Vercel deployment"
   git push origin main
   ```

2. **On Vercel Dashboard**
   - Click "New Project"
   - Import GitHub repository
   - Framework: "Other"
   - Click "Deploy"

3. **Add Environment Variables**
   - Go to Settings → Environment Variables
   - Add all required variables
   - Redeploy from latest commit

### Option 2: Vercel CLI

```bash
npm install -g vercel
vercel login
vercel --prod
```

---

## Environment Variables Required

Set these in Vercel Project Settings:

| Variable | Value | Example |
|----------|-------|---------|
| `OLLAMA_API_URL` | Your Ollama server URL | `http://localhost:11434` |
| `OLLAMA_MODEL` | Model name | `llama3.2` |
| `GROK_API_KEY` | Your Grok API key | (your key) |
| `FALLBACK_PROVIDER` | Fallback LLM | `grok` |
| `MAX_FILE_SIZE` | Max upload bytes | `10485760` |
| `CHUNK_SIZE` | Chunk size | `500` |
| `CHUNK_OVERLAP` | Chunk overlap | `100` |
| `TOP_K` | Retrieval count | `3` |

---

## Testing After Deployment

### 1. Health Check
```bash
curl https://your-project.vercel.app/api/health
```

Expected response:
```json
{
  "status": "ok",
  "ollama_url": "http://localhost:11434",
  "ollama_model": "llama3.2",
  "fallback_provider": "grok"
}
```

### 2. Test in Browser
- Visit `https://your-project.vercel.app`
- Upload a sample PDF
- Ask a question
- Verify answer with citations appears

### 3. Check Logs
- Vercel Dashboard → Deployments
- Click latest deployment
- View "Logs" tab for errors

---

## Important Notes

### ⚠️ Limitations

1. **Cold Starts**: First request may take 5-30 seconds
2. **Timeout**: 60 seconds on Pro, 10 seconds on Free
3. **No Persistent Storage**: Use external DB for production
4. **Ollama Accessibility**: Ollama must have public URL

### 📊 Scalability

For production use:
- Use external vector database (Pinecone, Weaviate)
- Replace Ollama with API-based LLM (OpenAI, Anthropic)
- Add request queuing for long operations
- Implement caching for frequent queries

---

## Auto-Deployment

Once GitHub is connected:
- Every push to `main` auto-deploys
- Preview deployments for PRs available
- Rollback to previous deployment anytime

---

## Next Steps

1. **Push to GitHub**
2. **Connect to Vercel**
3. **Add Environment Variables**
4. **Deploy & Test**
5. **Monitor Logs**
6. **Iterate on Features**

---

## Support

- 📖 [Full Deployment Guide](DEPLOYMENT.md)
- ⚡ [Quick Start](VERCEL_QUICK_START.md)
- ✓ [Deployment Checklist](VERCEL_DEPLOYMENT_CHECKLIST.md)
- 🔗 [Vercel Docs](https://vercel.com/docs)
