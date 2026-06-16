# Deployment Guide - Vercel

## Overview
This guide shows how to deploy your PDF RAG Chatbot to Vercel with a FastAPI backend and React/HTML frontend.

## Important Notes

### Backend Deployment Considerations
⚠️ **Ollama Support**: Vercel serverless functions have limitations:
- Cold start times: 5-30 seconds on first request
- Request timeout: 60 seconds (pro) / 10 seconds (free)
- No persistent storage between requests
- Memory limitations

**Solution**: Store vector embeddings and PDF data in a persistent external database (e.g., Pinecone, Supabase, MongoDB Atlas) rather than in-memory.

### Why Vercel?
- **Free tier** with generous limits
- **Easy GitHub integration**
- **Automatic deployments** on git push
- **Serverless functions** for Python backend
- **Static hosting** for frontend

## Prerequisites
1. GitHub account
2. Vercel account (free at vercel.com)
3. Your code pushed to GitHub
4. (Optional) External database for vector storage (Pinecone, Supabase, etc.)

## Step 1: Configure Environment Variables

### 1.1 Create `.env.local` for local development
```bash
cd pdf-rag-chatbot
cp .env.example .env.local
```

Edit `.env.local`:
```
OLLAMA_API_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2
GROK_API_KEY=your_grok_api_key
FALLBACK_PROVIDER=grok
MAX_FILE_SIZE=10485760
CHUNK_SIZE=500
CHUNK_OVERLAP=100
TOP_K=3
```

### 1.2 Create `.env.production` for Vercel
For production, you may want to use a different LLM provider since Ollama won't be accessible:

```
OLLAMA_API_URL=http://your-ollama-server.com:11434  # Or use external LLM service
OLLAMA_MODEL=llama3.2
GROK_API_KEY=your_grok_api_key
FALLBACK_PROVIDER=grok
MAX_FILE_SIZE=10485760
CHUNK_SIZE=500
CHUNK_OVERLAP=100
TOP_K=3
```

## Step 2: Verify Local Setup

### 2.1 Test backend locally
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r backend/requirements.txt
python -m uvicorn backend.app:app --reload --port 8000
```

### 2.2 Test frontend
Open `frontend/index.html` in your browser or use a local server:
```bash
cd frontend
python3 -m http.server 8080
```

Visit `http://localhost:8080`

## Step 3: Prepare for Vercel

### 3.1 Update requirements.txt
Make sure all dependencies are included:
```bash
cat backend/requirements.txt >> requirements.txt  # Add to root
```

Root `requirements.txt` should contain:
```
FastAPI==0.104.1
uvicorn==0.24.0
python-dotenv==1.0.0
PyPDF2==3.0.1
requests==2.31.0
numpy==1.24.3
scikit-learn==1.3.0
chromadb==0.4.10
```

### 3.2 Create `.vercelignore` (optional but recommended)
```
venv/
.git/
.env.local
node_modules/
__pycache__/
*.pyc
.pytest_cache/
.venv/
```

### 3.3 Push to GitHub
```bash
cd pdf-rag-chatbot
git add .
git commit -m "Prepare for Vercel deployment"
git push origin main
```

## Step 4: Deploy to Vercel

### 4.1 Connect GitHub Repository
1. Go to [vercel.com](https://vercel.com)
2. Click "New Project"
3. Select "Import Git Repository"
4. Search for and select your `pdf-rag-chatbot` repository
5. Click "Import"

### 4.2 Configure Project
1. **Project Name**: Keep default or customize
2. **Framework Preset**: Select "Other"
3. **Root Directory**: Keep default (or set to root if you have multiple projects)
4. **Build Command**: Leave empty (Vercel auto-detects)
5. **Output Directory**: Leave empty

### 4.3 Set Environment Variables
1. Go to "Settings" → "Environment Variables"
2. Add the following variables:
   - `OLLAMA_API_URL`: Your Ollama server URL (or external LLM service)
   - `OLLAMA_MODEL`: Model name (e.g., `llama3.2`)
   - `GROK_API_KEY`: Your Grok API key
   - `FALLBACK_PROVIDER`: `grok`
   - `MAX_FILE_SIZE`: `10485760`
   - `CHUNK_SIZE`: `500`
   - `CHUNK_OVERLAP`: `100`
   - `TOP_K`: `3`

3. Click "Deploy" for each environment (Production)

### 4.4 Deploy
1. Click "Deploy" button
2. Wait for deployment to complete (2-5 minutes)
3. You'll get a URL like `https://pdf-rag-chatbot.vercel.app`

## Step 5: Test Your Deployment

### 5.1 Test API endpoints
```bash
# Test health check
curl https://your-project.vercel.app/api/health

# Test upload (replace with an actual PDF file)
curl -F "file=@sample.pdf" https://your-project.vercel.app/api/upload

# Test ask
curl -X POST https://your-project.vercel.app/api/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What is this document about?"}'
```

### 5.2 Test in browser
Visit `https://your-project.vercel.app` and:
1. Upload a PDF file
2. Ask a question
3. Verify you get an answer with citations

## Step 6: Monitoring & Troubleshooting

### 6.1 View Logs
1. Go to Vercel Dashboard
2. Select your project
3. Click "Deployments"
4. View logs for the latest deployment

### 6.2 Common Issues

**Issue**: "502 Bad Gateway"
- **Cause**: Backend crash or timeout
- **Solution**: Check logs, verify dependencies in requirements.txt

**Issue**: "CORS errors in frontend"
- **Solution**: Already configured in `vercel.json` and `api/index.py`

**Issue**: "Timeout on upload"
- **Cause**: Large PDF or slow network
- **Solution**: Increase timeout in `vercel.json` or reduce MAX_FILE_SIZE

**Issue**: "Ollama not found"
- **Cause**: Ollama not accessible from Vercel
- **Solution**: Use external LLM service or self-hosted Ollama with public URL

### 6.3 Performance Optimization
- Use Grok API as primary (faster than local Ollama)
- Cache embeddings in external database
- Implement request queuing for long operations
- Consider upgrading to Vercel Pro for longer timeouts

## Step 7: Auto-Deployment

Once connected to GitHub:
1. Every push to `main` branch automatically redeploys
2. Create a `preview` branch for staging deployments
3. Use GitHub branch protection rules for safety

## Step 8: Custom Domain (Optional)

1. Go to Vercel Project Settings → Domains
2. Add your custom domain (e.g., `rag-chatbot.com`)
3. Follow DNS configuration instructions

## File Structure for Vercel
```
pdf-rag-chatbot/
├── api/
│   └── index.py              # FastAPI handler for Vercel
├── frontend/
│   ├── index.html
│   ├── script.js             # Updated with dynamic API URL
│   ├── style.css
│   └── styles.css
├── backend/
│   ├── __init__.py
│   ├── app.py
│   ├── config.py
│   ├── pdf_processor.py
│   ├── chunker.py
│   ├── vector_store.py
│   ├── llm_handler.py
│   └── requirements.txt
├── .env.example
├── .vercelignore
├── vercel.json               # Deployment configuration
├── requirements.txt          # Python dependencies
└── README.md
```

## Next Steps

1. **Add Database**: Implement persistent storage (Pinecone, Supabase)
2. **User Authentication**: Add login/signup (Auth0, Firebase)
3. **Analytics**: Track usage (Vercel Analytics, Posthog)
4. **Error Tracking**: Set up Sentry for error monitoring
5. **CI/CD**: Add GitHub Actions for testing before deploy

## Support & Resources
- [Vercel Documentation](https://vercel.com/docs)
- [FastAPI on Vercel](https://vercel.com/guides/deploying-a-fastapi-application-with-vercel)
- [Python Runtime](https://vercel.com/docs/concepts/functions/serverless-functions/supported-languages#python)

### 2.3 Create initial commit

```bash
git commit -m "Initial commit: PDF RAG Chatbot"
```

### 2.4 Create GitHub repository

1. Go to github.com
2. Click "New repository"
3. Name it: `pdf-rag-chatbot`
4. Don't initialize with README (we have one)
5. Click "Create repository"

### 2.5 Push to GitHub

```bash
git remote add origin https://github.com/YOUR_USERNAME/pdf-rag-chatbot.git
git branch -M main
git push -u origin main
```

**Note:** Replace `YOUR_USERNAME` with your GitHub username.

## Step 3: Deploy to Vercel

### 3.1 Sign in to Vercel

Go to vercel.com and sign in with GitHub.

### 3.2 Import Project

1. Click "New Project"
2. Click "Import Git Repository"
3. Select your `pdf-rag-chatbot` repository
4. Click "Import"

### 3.3 Configure Project

1. **Project Name:** `pdf-rag-chatbot`
2. **Framework Preset:** Select "Other" (since we have custom setup)
3. **Root Directory:** Leave blank (or select `/`)

### 3.4 Add Environment Variables

In Vercel dashboard, add these environment variables:

```
OLLAMA_API_URL = http://localhost:11434
OLLAMA_MODEL = llama2
OPENAI_API_KEY = sk-your_key_here
GROK_API_KEY = your_key_here
FALLBACK_PROVIDER = openai
```

⚠️ **IMPORTANT:** Never commit `.env` file to GitHub!

### 3.5 Deploy

Click "Deploy" button and wait for deployment to complete.

## Step 4: Update Frontend API URL

After deployment, update the frontend to use your Vercel URL:

### 4.1 Get your Vercel URL

It will be something like: `https://pdf-rag-chatbot.vercel.app`

### 4.2 Update `frontend/script.js`

Change:
```javascript
const API_BASE_URL = 'http://localhost:5000/api';
```

To:
```javascript
const API_BASE_URL = 'https://pdf-rag-chatbot.vercel.app/api';
```

### 4.3 Commit and push

```bash
git add frontend/script.js
git commit -m "Update API URL for production"
git push origin main
```

Vercel will automatically redeploy!

## Step 5: Important Limitations

### Serverless Constraints
- **File uploads:** Limited to file size limits
- **Execution time:** Functions timeout after 60 seconds
- **Ollama:** Cannot run on Vercel's serverless. Use only OpenAI/Grok as fallback

## Alternative: Deploy Backend Separately

If you want to keep Ollama running, deploy backend to:
- **Heroku** (free tier ended, but check alternatives)
- **Railway.app**
- **Render**
- **Own VPS**

Then point frontend to that backend URL.

## Troubleshooting

### Deployment fails
1. Check build logs in Vercel dashboard
2. Verify all dependencies are in `requirements.txt`
3. Check `vercel.json` syntax

### API returns 500 errors
1. Check function logs in Vercel dashboard
2. Verify environment variables are set
3. Test locally first

### Frontend can't reach API
1. Make sure API URL is updated in `frontend/script.js`
2. Check CORS configuration in Flask app
3. Verify API endpoint is working: `https://your-url.vercel.app/api/health`

## Making Updates

After deployment, any push to `main` branch automatically:
1. Triggers a new build
2. Deploys new version
3. Old version becomes previous deployment

You can revert to previous version in Vercel dashboard if needed.

## Next Steps

Once deployed, you have a live PDF RAG Chatbot! Share the URL with others.

For advanced features, consider:
- Adding user authentication
- Storing conversations in a database
- Supporting multiple PDFs
- Adding search functionality
