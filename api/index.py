"""
Vercel serverless handler for FastAPI backend
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import sys
import os
from pathlib import Path

# Add backend to path
backend_path = os.path.join(os.path.dirname(__file__), '..')
sys.path.insert(0, backend_path)

from backend.config import config
from backend.pdf_processor import PDFProcessor
from backend.chunker import Chunker
from backend.vector_store import VectorStore
from backend.llm_handler import LLMHandler
from fastapi import UploadFile, File, HTTPException, Body

app = FastAPI(title='PDF RAG Chatbot API')

# CORS configuration for Vercel deployment
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

# Initialize components
pdf_processor = PDFProcessor()
chunker = Chunker(chunk_size=config.CHUNK_SIZE, chunk_overlap=config.CHUNK_OVERLAP)
vector_store = VectorStore()
llm_handler = LLMHandler()

state = {
    'filename': None,
    'chunk_count': 0,
    'ready': False,
}

@app.get('/api/health')
def health():
    """Health check endpoint"""
    return {
        'status': 'ok',
        'ollama_url': config.OLLAMA_API_URL,
        'ollama_model': config.OLLAMA_MODEL,
        'fallback_provider': config.FALLBACK_PROVIDER,
    }

@app.post('/api/upload')
async def upload(file: UploadFile = File(...)):
    """Upload and process PDF"""
    if not file.filename.lower().endswith('.pdf'):
        raise HTTPException(status_code=400, detail='Only PDF files are allowed.')

    content = await file.read()
    if len(content) > config.MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail='File is too large.')

    # Create upload directory if it doesn't exist
    upload_folder = Path(config.UPLOAD_FOLDER)
    upload_folder.mkdir(parents=True, exist_ok=True)
    
    upload_path = upload_folder / file.filename
    upload_path.write_bytes(content)

    text = pdf_processor.read_pdf(str(upload_path))
    if not text:
        raise HTTPException(status_code=400, detail='PDF contains no readable text.')

    chunks = chunker.chunk_text(text)
    if not chunks:
        raise HTTPException(status_code=400, detail='Unable to split PDF text into chunks.')

    vector_store.add_documents(chunks)

    state['filename'] = file.filename
    state['chunk_count'] = len(chunks)
    state['ready'] = True

    return {
        'success': True,
        'filename': file.filename,
        'num_chunks': len(chunks),
        'message': 'PDF uploaded and processed successfully.',
    }

@app.post('/api/ask')
def ask(question: dict = Body(...)):
    """Ask a question about the uploaded PDF"""
    if not state['ready']:
        raise HTTPException(status_code=400, detail='Please upload a PDF first.')

    user_question = question.get('question', '').strip()
    if not user_question:
        raise HTTPException(status_code=400, detail='Question is required.')

    results = vector_store.query(user_question, top_k=config.TOP_K)
    documents = results.get('documents', [])
    distances = results.get('distances', [])

    if not documents:
        return {
            'answer': 'The information is not present in the PDF',
            'sources': [],
            'chunks_retrieved': 0,
        }

    answer = llm_handler.generate_answer(user_question, documents)

    sources = []
    for index, (text, distance) in enumerate(zip(documents, distances), start=1):
        sources.append({
            'id': f'chunk_{index}',
            'text': text[:250] + ('...' if len(text) > 250 else ''),
            'score': round(1 - distance if distance is not None else 0, 3),
        })

    return {
        'answer': answer,
        'sources': sources,
        'chunks_retrieved': len(documents),
        'pdf_filename': state['filename'],
    }

@app.get('/api/pdf-info')
def pdf_info():
    """Get PDF information"""
    return {
        'loaded': state['ready'],
        'filename': state['filename'],
        'chunk_count': state['chunk_count'],
    }

@app.post('/api/reset')
def reset():
    """Reset the vector store and state"""
    vector_store.reset()
    state['filename'] = None
    state['chunk_count'] = 0
    state['ready'] = False
    return {'success': True, 'message': 'PDF state has been reset.'}
