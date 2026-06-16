# Quick Reference

## Running the App

### Terminal 1: Start Ollama
```bash
ollama serve
```

### Terminal 2: Start Backend
```bash
cd pdf-rag-chatbot
source venv/bin/activate  # Mac/Linux
# or
# venv\Scripts\activate  # Windows

python backend/app.py
```

### Browser: Open Frontend
```
Open: frontend/index.html
Or:   http://localhost:5000
```

---

## File Structure

```
backend/app.py           Main server
backend/pdf_processor.py PDF reading
backend/embeddings.py    Vector conversion
backend/rag_engine.py    Finding relevant chunks
backend/llm_handler.py   AI responses
backend/config.py        Settings

frontend/index.html      Web page
frontend/styles.css      Colors & layout
frontend/script.js       User interactions

.env                     Your API keys (don't share!)
```

---

## Common Tasks

### Change LLM Model
Edit `.env`:
```
OLLAMA_MODEL=mistral
```

### Add API Key
Edit `.env`:
```
OPENAI_API_KEY=sk-abc123...
```

### Increase Chunk Size
Edit `backend/config.py`:
```python
CHUNK_SIZE = 1000  # Was 500
```

### Change Colors
Edit `frontend/styles.css`:
```css
--primary-color: #ff0000;  /* Change to red */
```

---

## API Endpoints

```
GET  /api/health          Status check
POST /api/upload          Upload PDF
POST /api/chat            Ask question
GET  /api/pdf-info        Current PDF info
POST /api/reset           Unload PDF
```

---

## Environment Variables

```
OLLAMA_API_URL      Ollama server URL
OLLAMA_MODEL        Which Ollama model
OPENAI_API_KEY      Your OpenAI key
GROK_API_KEY        Your Grok key
FALLBACK_PROVIDER   openai or grok
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Backend won't start | Make sure Ollama is running |
| Can't upload PDF | File too large or format wrong |
| No answer | Check API key / internet |
| Slow responses | Try smaller Ollama model |
| Frontend blank | Make sure backend is running |

---

## Deployment

See `DEPLOYMENT.md` for Vercel setup

---

## Learning Resources

- `SETUP.md` - Detailed setup instructions
- `GIT_GUIDE.md` - Git and GitHub guide
- `ARCHITECTURE.md` - How everything works
- `API_KEYS.md` - API key configuration
