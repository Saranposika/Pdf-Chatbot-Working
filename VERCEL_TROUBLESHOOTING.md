# Vercel Deployment Troubleshooting

## Common Issues & Solutions

### 🔴 Issue: 502 Bad Gateway

**Symptoms**: Getting `502 Bad Gateway` error after upload or ask

**Possible Causes**:
1. Missing dependencies in `requirements.txt`
2. Environment variables not set
3. Backend module import errors
4. Ollama/LLM server unreachable

**Solutions**:
```bash
# 1. Check Vercel logs
vercel logs --tail

# 2. Verify requirements.txt has all packages
cat requirements.txt

# 3. Test locally first
python -m uvicorn backend.app:app --reload --port 8000

# 4. Check environment variables in Vercel dashboard
# Settings → Environment Variables
```

---

### 🔴 Issue: 404 Not Found on API Routes

**Symptoms**: API requests return 404

**Possible Causes**:
1. `api/index.py` not deployed
2. Routes in `vercel.json` misconfigured
3. Frontend calling wrong endpoint

**Solutions**:
```bash
# 1. Verify api/index.py exists
ls -la api/index.py

# 2. Check vercel.json routes are correct
cat vercel.json

# 3. Check frontend is calling /api/* endpoints
grep "API_BASE_URL" frontend/script.js

# 4. Deploy again
git push origin main
```

---

### 🔴 Issue: CORS Error

**Symptoms**: Browser console shows CORS errors

**Possible Causes**:
1. CORS headers not configured
2. Frontend calling wrong domain
3. Wrong environment variable for API

**Solutions**:
```javascript
// Check frontend script.js uses correct URL
const API_BASE_URL = window.location.hostname === 'localhost' 
  ? 'http://localhost:8000' 
  : '/api';

// CORS is already configured in:
// - api/index.py (FastAPI middleware)
// - vercel.json (headers section)
```

---

### 🔴 Issue: Timeout (Request took too long)

**Symptoms**: Upload or ask times out

**Possible Causes**:
1. Large PDF file
2. Slow Ollama/LLM server
3. Network issues

**Solutions**:
```bash
# 1. Reduce file size limit
# Edit .env: MAX_FILE_SIZE=5242880

# 2. Use Grok (faster) instead of Ollama
# Set FALLBACK_PROVIDER=grok in environment

# 3. Upgrade to Vercel Pro (longer timeouts)
# Free: 10 seconds, Pro: 60 seconds

# 4. Implement request queuing for long operations
```

---

### 🔴 Issue: "Ollama not found" or LLM errors

**Symptoms**: Questions return errors about Ollama

**Possible Causes**:
1. Ollama not accessible from Vercel
2. Wrong `OLLAMA_API_URL` configured
3. Model not pulled on Ollama

**Solutions**:
```bash
# 1. Use Grok instead of Ollama
FALLBACK_PROVIDER=grok
GROK_API_KEY=your_actual_key

# 2. If using Ollama, expose it publicly
# Option A: SSH tunnel
ssh -R 11434:localhost:11434 user@server

# Option B: Use ngrok
ngrok http 11434

# 3. Verify model is pulled on Ollama
ollama list
ollama pull llama3.2
```

---

### 🔴 Issue: "Module not found" errors

**Symptoms**: `ModuleNotFoundError: No module named 'backend'`

**Solutions**:
```bash
# 1. Ensure requirements.txt has all dependencies
pip freeze > requirements.txt

# 2. Check backend/__init__.py exists
ls -la backend/__init__.py

# 3. Redeploy
git push origin main
```

---

### 🔴 Issue: Frontend not loading

**Symptoms**: Blank page or 404 on vercel.app

**Possible Causes**:
1. Frontend files not in correct location
2. vercel.json routes incorrect

**Solutions**:
```bash
# 1. Verify frontend structure
ls -la frontend/
# Should contain: index.html, script.js, style.css, styles.css

# 2. Check vercel.json has correct routes
grep "frontend" vercel.json

# 3. View build logs
vercel logs --tail
```

---

## Useful Commands

### View Vercel Logs
```bash
vercel logs --tail
```

### Check Deployment Status
```bash
vercel status
```

### View Environment Variables
```bash
vercel env list
```

### Rebuild & Redeploy
```bash
git push origin main
# OR manually:
vercel --prod --force
```

### Test API Locally
```bash
# Start backend
python -m uvicorn backend.app:app --reload

# In another terminal, test endpoint
curl http://localhost:8000/health
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What is this?"}'
```

---

## Debug Checklist

Before asking for help, verify:

- [ ] `api/index.py` exists and has no syntax errors
- [ ] `vercel.json` is valid JSON
- [ ] All environment variables set in Vercel dashboard
- [ ] `requirements.txt` contains all dependencies
- [ ] Backend works locally (`localhost:8000`)
- [ ] Frontend loads locally
- [ ] Latest code pushed to GitHub
- [ ] No secrets in code (check `.gitignore`)

---

## Getting Help

1. **Check Vercel Logs**: `vercel logs --tail`
2. **Test Locally**: Reproduce issue on `localhost`
3. **Search Issues**: Look for similar problems in GitHub Issues
4. **Ask in Community**: Vercel Discord, Stack Overflow
5. **Contact Vercel Support**: For account/infrastructure issues

---

## Performance Tips

```
Optimization Order:
1. Use Grok (faster than Ollama)
2. Reduce chunk size (faster processing)
3. Reduce TOP_K (fewer embeddings to search)
4. Upgrade to Vercel Pro (longer timeout)
5. Use external database (faster retrieval)
6. Enable caching (repeated queries)
7. Implement async processing (non-blocking)
```
