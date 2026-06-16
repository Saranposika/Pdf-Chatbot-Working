# Deployment Guide - Vercel

## Overview
This guide shows how to deploy your PDF RAG Chatbot to Vercel.

## Why Vercel?
- **Free tier** with generous limits
- **Easy GitHub integration**
- **Automatic deployments** on git push
- **Serverless functions** support

## Prerequisites
1. GitHub account
2. Vercel account (sign up at vercel.com)
3. Your code pushed to GitHub

## Step 1: Prepare for Vercel

### 1.1 Create `api/` folder for serverless functions

```bash
mkdir -p api
```

### 1.2 Create `api/index.py` (Vercel serverless function)

Move your Flask backend to work as a serverless function:

```python
# api/index.py
from flask import Flask
from flask_cors import CORS
import sys
import os

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from backend.app import app

# Create Vercel handler
def handler(request):
    return app(request)
```

### 1.3 Create `vercel.json` configuration

```json
{
  "version": 2,
  "builds": [
    {
      "src": "api/index.py",
      "use": "@vercel/python"
    },
    {
      "src": "frontend",
      "use": "@vercel/static"
    }
  ],
  "routes": [
    {
      "src": "/api/(.*)",
      "dest": "api/index.py"
    },
    {
      "src": "/(.*)",
      "dest": "frontend/$1"
    }
  ]
}
```

### 1.4 Create `requirements.txt` for Python dependencies

```
Flask==2.3.2
Flask-CORS==4.0.0
python-dotenv==1.0.0
PyPDF2==3.0.1
requests==2.31.0
numpy==1.24.3
scipy==1.11.1
```

## Step 2: Git Setup

### 2.1 Initialize Git (if not done)

```bash
cd /path/to/pdf-rag-chatbot
git init
```

### 2.2 Add all files

```bash
git add .
```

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
