# PDF RAG Chatbot - Vercel Deployment Checklist

## Pre-Deployment ✓

- [ ] Ensure code is pushed to GitHub
- [ ] All environment variables configured locally
- [ ] Frontend tests pass
- [ ] Backend API responds correctly on localhost:8000
- [ ] Frontend loads on localhost:3000/8080
- [ ] requirements.txt contains all Python dependencies
- [ ] .gitignore prevents secrets from being committed

## Vercel Deployment Steps

### 1. Create Vercel Account
- [ ] Sign up at vercel.com
- [ ] Connect GitHub account

### 2. Deploy Project
- [ ] Click "New Project"
- [ ] Import GitHub repository
- [ ] Framework: Select "Other"
- [ ] Build Command: Leave blank
- [ ] Output Directory: Leave blank

### 3. Environment Variables
Add in Vercel Settings → Environment Variables:
- [ ] `OLLAMA_API_URL` = Your Ollama/LLM server URL
- [ ] `OLLAMA_MODEL` = `llama3.2` (or your model)
- [ ] `GROK_API_KEY` = Your Grok API key
- [ ] `FALLBACK_PROVIDER` = `grok`
- [ ] `MAX_FILE_SIZE` = `10485760`
- [ ] `CHUNK_SIZE` = `500`
- [ ] `CHUNK_OVERLAP` = `100`
- [ ] `TOP_K` = `3`

### 4. Deploy
- [ ] Click "Deploy"
- [ ] Wait for build completion (2-5 minutes)
- [ ] Get deployment URL

## Post-Deployment Testing

### Health Check
```bash
curl https://your-project.vercel.app/api/health
```

### Upload Test
- [ ] Open https://your-project.vercel.app
- [ ] Upload sample PDF
- [ ] Verify success message

### Ask Question Test
- [ ] Enter a question in the text field
- [ ] Click "Ask"
- [ ] Verify answer appears with citations

## Troubleshooting

### 502 Bad Gateway
1. Check Vercel logs
2. Verify all dependencies in requirements.txt
3. Test backend locally first

### CORS Errors
- Already configured in vercel.json
- Check browser console for specific errors

### Timeout Issues
- Reduce PDF file size
- Use external LLM service instead of Ollama
- Implement request queuing

### API Returns 404
- Verify routes in vercel.json
- Check frontend is calling `/api/*` endpoints
- Ensure api/index.py is present

## After Successful Deployment

- [ ] Add custom domain (optional)
- [ ] Set up monitoring/error tracking
- [ ] Configure auto-redeployment from GitHub
- [ ] Document API endpoints for users
- [ ] Add deployment URL to README

## Quick Links

- Vercel Dashboard: https://vercel.com/dashboard
- Project Logs: https://vercel.com/dashboard/your-project
- Documentation: https://vercel.com/docs
