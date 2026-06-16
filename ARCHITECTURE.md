# Architecture & How Everything Works Together

## System Overview

```
┌─────────────┐
│  Browser    │
│ (Frontend)  │
└─────────────┘
       ↕
    HTTP API
       ↕
┌─────────────────────┐
│  Flask Backend      │
│  (http://localhost  │
│      :5000)         │
└─────────────────────┘
       ↕
    ↙ ↓ ↘
   /  |  \
  /   |   \
[PDF] [RAG] [LLM Handler]
[Processor][Engine]
       ↕      ↕         ↕
       |      |    ┌────────────┐
       |      |    │ Ollama     │
       |      |    │ (Local)    │
       |      |    └────────────┘
       |      |         ↕
       |      ├─────────┴─ Fallback ─→ OpenAI / Grok
       ↓      ↓
    [Text]  [Vector Database]
    [Chunks](In Memory)
```

---

## Component Breakdown

### 1. Frontend (HTML/CSS/JavaScript)

**Files:** `frontend/index.html`, `frontend/styles.css`, `frontend/script.js`

**Responsibilities:**
- Display UI (upload area, chat interface)
- Handle file uploads
- Send questions to backend
- Display answers and sources
- Show loading states

**Key Functions:**
```javascript
uploadPdf()      // Upload PDF file
sendQuestion()   // Send question to backend
addMessage()     // Display chat message
updateSources()  // Show relevant chunks
```

---

### 2. Backend - Flask App

**File:** `backend/app.py`

**Responsibilities:**
- Run web server on port 5000
- Handle API requests
- Coordinate all components
- Manage PDF uploads

**Endpoints:**
```
GET  /api/health       # Check if backend is running
POST /api/upload       # Upload and process PDF
POST /api/chat         # Answer question
GET  /api/pdf-info     # Get current PDF info
POST /api/reset        # Unload PDF
```

---

### 3. PDF Processor

**File:** `backend/pdf_processor.py`

**Responsibilities:**
- Read PDF file
- Extract text from all pages
- Clean and normalize text
- Split into chunks (smart boundaries)
- Handle overlapping chunks

**Process:**
```
PDF File
    ↓
Extract Text (page by page)
    ↓
Clean Text (remove special chars)
    ↓
Split into Chunks (at sentence boundaries)
    ↓
Return List of Chunks
```

**Why chunks?**
- LLMs have token limits
- Smaller context = faster responses
- Easier to find relevant information
- Preserves document structure

---

### 4. Embeddings (Vector Conversion)

**File:** `backend/embeddings.py`

**Responsibilities:**
- Convert text to numerical vectors
- Calculate similarity between vectors
- No external dependencies (simple TF-IDF like)

**Process:**
```
Text: "The cat sat on the mat"
     ↓
Tokenize: ["the", "cat", "sat", "on", "the", "mat"]
     ↓
Build Vocabulary: cat→5, sat→12, mat→18, ...
     ↓
Count Frequencies: [0, 0, ..., 2, 1, 1, 0, ..., 1]
     ↓
Normalize: [0, 0, ..., 0.67, 0.33, 0.33, 0, ..., 0.33]
     ↓
Vector: [0.67, 0.33, 0.33, ..., 0.33]
```

**Similarity:**
Uses cosine similarity (0 = completely different, 1 = identical)

---

### 5. RAG Engine

**File:** `backend/rag_engine.py`

**Responsibilities:**
- Store chunks and their embeddings
- Retrieve relevant chunks for queries
- Format context for LLM
- Generate RAG prompts

**Retrieval Process:**
```
Question: "What is artificial intelligence?"
     ↓
Convert to Vector
     ↓
Compare with all chunks (cosine similarity)
     ↓
Sort by similarity score
     ↓
Take top 5 chunks
     ↓
Format as context for LLM
     ↓
Prompt: "Based on the document:
         [chunk 1]
         [chunk 2]
         ...
         Question: What is artificial intelligence?"
```

---

### 6. LLM Handler (AI Brain)

**File:** `backend/llm_handler.py`

**Responsibilities:**
- Try Ollama first (local, free)
- Fallback to OpenAI if Ollama fails
- Fallback to Grok if OpenAI fails
- Handle API calls with timeouts

**Fallback Logic:**
```
Try Ollama (Local LLM)
    ↓ Connection Error?
    ↓
Try OpenAI (if FALLBACK_PROVIDER=openai)
    ↓ No API key or Error?
    ↓
Try Grok (if available)
    ↓ Failure?
    ↓
Return error message
```

**Why three options?**
- **Ollama:** Fast, free, private, but less accurate
- **OpenAI:** Accurate, costs $, reliable
- **Grok:** Alternative, similar to OpenAI

---

### 7. Configuration

**File:** `backend/config.py`

**Responsibilities:**
- Store all configuration constants
- Read from `.env` file
- Provide sensible defaults

**Key Settings:**
```python
CHUNK_SIZE = 500           # Characters per chunk
CHUNK_OVERLAP = 100        # Overlap for context
TOP_K_CHUNKS = 5           # Chunks to retrieve
SIMILARITY_THRESHOLD = 0.3 # Minimum similarity
```

---

## Data Flow: Upload PDF

```
1. User clicks upload
2. Frontend reads file
3. POST /api/upload with file
4. Backend receives file
5. PDF Processor:
   - Opens PDF
   - Extracts text
   - Cleans text
   - Chunks into pieces
6. Embeddings:
   - Converts each chunk to vector
   - Stores vectors
7. RAG Engine:
   - Stores chunks
   - Stores embeddings
   - Ready for questions
8. Return success message
9. Frontend shows file info
   - Filename
   - Number of chunks
   - Total size
```

---

## Data Flow: Answer Question

```
1. User types question
2. Frontend POST /api/chat with question
3. Backend receives question
4. RAG Engine:
   - Convert question to vector
   - Find 5 most similar chunks
   - If relevance > threshold, use them
5. Format prompt with context
6. LLM Handler:
   - Try Ollama (wait 60s)
   - If fails, try OpenAI
   - If fails, try Grok
   - If all fail, return error
7. Get response from LLM
8. Return to frontend:
   - Answer text
   - Source chunks
   - Similarity scores
9. Frontend:
   - Display answer
   - Show sources on right sidebar
```

---

## Why This Architecture?

### Separation of Concerns
- Each module has one job
- Easy to understand and modify
- Easy to test and debug

### Flexibility
- Swap embedding methods
- Add new LLM providers
- Change chunking strategy
- Modify RAG retrieval

### Scalability
- Can add database for chunk storage
- Can use GPU for embeddings
- Can cache results
- Can add user authentication

### Local-First with Fallback
- Works offline with Ollama
- Doesn't fail if Ollama is down
- Seamless API fallback
- User controls which LLM to use

---

## Performance Characteristics

| Component | Time | Cost |
|-----------|------|------|
| PDF Upload (10 pages) | 2-5s | Free |
| Chunking | Instant | Free |
| Embedding (100 chunks) | <1s | Free |
| Similarity Search | <100ms | Free |
| Ollama Generation | 5-30s | Free |
| OpenAI Generation | 1-3s | $0.02 |
| Total End-to-End | 6-40s | $0 or $0.02 |

---

## Future Improvements

1. **Database Integration**
   - Store chunks in PostgreSQL
   - Support multiple PDFs
   - User persistence

2. **Advanced Embeddings**
   - Sentence transformers
   - GPU acceleration
   - Semantic search

3. **Features**
   - Conversation history
   - PDF highlighting
   - Export answers
   - Web scraping

4. **Deployment**
   - Docker containerization
   - Auto-scaling
   - Load balancing
   - Monitoring

5. **Advanced RAG**
   - Hybrid search (semantic + keyword)
   - Re-ranking
   - Query expansion
   - Multi-turn conversations

---

## Debugging Tips

**Check PDF Processor:**
```python
from backend.pdf_processor import PDFProcessor
processor = PDFProcessor()
chunks = processor.process_pdf("path/to/pdf.pdf")
print(f"Number of chunks: {len(chunks)}")
print(f"First chunk: {chunks[0][:100]}")
```

**Check Embeddings:**
```python
from backend.embeddings import SimpleEmbedding
embedder = SimpleEmbedding()
chunks = ["Hello world", "Hi there"]
embeddings = embedder.embed(chunks)
print(f"Embedding shape: {embeddings.shape}")
```

**Check LLM:**
```python
from backend.llm_handler import LLMHandler
llm = LLMHandler()
answer = llm.generate("What is Python?")
print(f"Answer: {answer}")
```

---

Good luck! 🚀
