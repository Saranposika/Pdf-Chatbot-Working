# API Keys & Configuration Guide

## Complete Reference

### Ollama Configuration

**What is Ollama?**
- Local LLM running on your computer
- Free and private
- No internet required
- Slower but free

**Setup:**
```bash
# Install from https://ollama.ai

# Download a model:
ollama pull llama2        # ~4GB, good accuracy
ollama pull mistral       # ~4GB, faster
ollama pull neural-chat   # Small, fast

# Start Ollama:
ollama serve

# Test it:
curl http://localhost:11434/api/generate -d '{
  "model": "llama2",
  "prompt": "Hello"
}'
```

**Configuration in `.env`:**
```
OLLAMA_API_URL=http://localhost:11434
OLLAMA_MODEL=llama2
```

---

### OpenAI Configuration

**What is OpenAI?**
- Cloud LLM service
- Very accurate
- Costs money ($0.02-0.05 per question)
- Fast responses

**Get API Key:**
1. Visit https://platform.openai.com/account/api-keys
2. Create account (requires credit card)
3. Click "Create new secret key"
4. Copy the key (starts with `sk-`)

**Testing:**
```bash
curl https://api.openai.com/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer sk-YOUR_KEY_HERE" \
  -d '{
    "model": "gpt-3.5-turbo",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

**Configuration in `.env`:**
```
OPENAI_API_KEY=sk-your_actual_key_here
FALLBACK_PROVIDER=openai
```

**Pricing:**
- gpt-3.5-turbo: ~$0.0015 per 1K input tokens
- Average question: 500 input + 200 output tokens = $0.001

**Billing:**
- Check usage: https://platform.openai.com/usage
- Set spending limits in settings

---

### Grok Configuration

**What is Grok?**
- Alternative to OpenAI
- Made by xAI (Elon Musk's company)
- Similar pricing and capabilities
- Newer but good quality

**Get API Key:**
1. Visit https://x.ai
2. Sign up / Log in
3. Go to API section
4. Get your API key

**Testing:**
```bash
curl https://api.x.ai/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_KEY_HERE" \
  -d '{
    "model": "grok-beta",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

**Configuration in `.env`:**
```
GROK_API_KEY=your_grok_key_here
FALLBACK_PROVIDER=grok
```

---

## .env File Template

```bash
# ============================================
# Local LLM (Ollama)
# ============================================
OLLAMA_API_URL=http://localhost:11434
OLLAMA_MODEL=llama2

# ============================================
# Fallback API Keys
# ============================================
# Get from: https://platform.openai.com/account/api-keys
OPENAI_API_KEY=sk-YOUR_KEY_HERE

# Get from: https://x.ai
GROK_API_KEY=YOUR_KEY_HERE

# Which fallback to try first: openai or grok
FALLBACK_PROVIDER=openai

# ============================================
# Other Settings (usually don't change)
# ============================================
# CHUNK_SIZE=500
# CHUNK_OVERLAP=100
# TOP_K_CHUNKS=5
# SIMILARITY_THRESHOLD=0.3
```

---

## Troubleshooting API Keys

### "OpenAI API key not configured"
- Check .env file has `OPENAI_API_KEY=sk-...`
- Make sure key starts with `sk-`
- No spaces around the `=`

### "Invalid API Key"
- Make sure you copied the full key
- Key might have expired
- Generate a new key

### "Quota exceeded"
- Check your spending at https://platform.openai.com/usage
- Set spending limit in account settings
- Wait for next billing period

### "Rate limited"
- You're making requests too fast
- Wait a few seconds between questions
- Upgrade your plan

---

## Security Best Practices

1. **Never commit .env to Git**
   - Add to .gitignore (already done)
   - Your API keys will be exposed!

2. **Never share API keys**
   - Anyone with your key can use (and pay for) it
   - Keys in error messages will be logged

3. **Use minimal permissions**
   - Some services let you restrict key usage
   - Only allow API calls (not account access)

4. **Rotate keys regularly**
   - Generate new keys periodically
   - Delete old ones

5. **Monitor usage**
   - Check billing dashboard regularly
   - Set spending alerts

---

## Comparison Table

| Feature | Ollama | OpenAI | Grok |
|---------|--------|--------|------|
| Cost | Free | $0.001-0.1/q | $0.001-0.1/q |
| Speed | Slow (5-30s) | Fast (1-3s) | Fast (1-3s) |
| Accuracy | Good | Excellent | Good |
| Internet | Not needed | Required | Required |
| Privacy | 100% local | Uses OpenAI API | Uses xAI API |
| Setup | Easy | Need account | Need account |

---

## Optimization Tips

### Save Money on OpenAI

1. **Use gpt-3.5-turbo** (not gpt-4)
2. **Reduce context size** - Fewer chunks = cheaper
3. **Cache results** - Don't re-ask same question
4. **Use Ollama first** - Only fallback when needed

### Improve Ollama Speed

1. **Use smaller model**: `mistral` instead of `llama2`
2. **Run on GPU**: NVIDIA CUDA / Metal support
3. **Lower precision**: fp8 instead of fp16
4. **Batch requests**: Ask multiple questions together

### Improve Answer Quality

1. **Use better model**: gpt-4 or claude (costs more)
2. **Better chunking**: Smaller, more focused chunks
3. **Better retrieval**: Increase TOP_K_CHUNKS
4. **Custom prompts**: Better system prompts

---

## FAQ

**Q: Do I need API keys to start?**
A: No! Ollama is free and works locally. API keys are only for fallback.

**Q: Will Ollama work offline?**
A: Yes! It's completely local. You need internet only for OpenAI/Grok.

**Q: How much will it cost?**
A: Depends! Ollama is free. OpenAI ~$0.02 per question. You control it.

**Q: Can I use both Ollama and OpenAI?**
A: Yes! Try Ollama first (free), fall back to OpenAI (paid) if needed.

**Q: How do I hide my API keys?**
A: Use .env file (never commit it). Use environment variables in production.

---

Need help? Check SETUP.md or ARCHITECTURE.md
