"""
RAG (Retrieval-Augmented Generation) Engine
Retrieves relevant chunks and generates answers
"""

import numpy as np
from typing import List, Tuple
from embeddings import SimpleEmbedding
from backend.config import config

class RAGEngine:
    """Retrieval-Augmented Generation engine"""
    
    def __init__(self):
        """Initialize RAG engine"""
        self.embedder = SimpleEmbedding()
        self.chunks = []
        self.embeddings = None
    
    def add_chunks(self, chunks: List[str]) -> None:
        """
        Add chunks to the RAG engine
        
        Args:
            chunks: List of text chunks
        """
        self.chunks = chunks
        # Generate embeddings for all chunks
        self.embeddings = self.embedder.embed(chunks)
    
    def retrieve_relevant_chunks(self, query: str, top_k: int = None) -> List[Tuple[str, float]]:
        """
        Retrieve most relevant chunks for a query
        
        Args:
            query: User's question
            top_k: Number of chunks to retrieve (uses config if None)
            
        Returns:
            List of (chunk_text, similarity_score) tuples
        """
        if top_k is None:
            top_k = config.TOP_K_CHUNKS
        
        if not self.chunks or self.embeddings is None:
            return []
        
        # Embed query
        query_embedding = self.embedder.embed([query])[0]
        
        # Calculate similarity scores
        similarities = []
        for i, chunk_embedding in enumerate(self.embeddings):
            score = SimpleEmbedding.cosine_similarity(
                query_embedding, 
                chunk_embedding
            )
            similarities.append((i, score))
        
        # Sort by similarity (descending)
        similarities.sort(key=lambda x: x[1], reverse=True)
        
        # Get top-k chunks above threshold
        results = []
        for idx, score in similarities[:top_k]:
            if score >= config.SIMILARITY_THRESHOLD:
                results.append((self.chunks[idx], score))
        
        return results
    
    def format_context(self, chunks: List[Tuple[str, float]]) -> str:
        """
        Format retrieved chunks into context for LLM
        
        Args:
            chunks: List of (chunk_text, score) tuples
            
        Returns:
            Formatted context string
        """
        if not chunks:
            return "No relevant information found in the document."
        
        context = "Based on the document:\n\n"
        for i, (chunk, score) in enumerate(chunks, 1):
            context += f"[Source {i} (relevance: {score:.2f})]:\n{chunk}\n\n"
        
        return context
    
    def generate_rag_prompt(self, query: str, chunks: List[Tuple[str, float]]) -> str:
        """
        Generate prompt for LLM with context
        
        Args:
            query: User's question
            chunks: Retrieved chunks
            
        Returns:
            Complete prompt for LLM
        """
        context = self.format_context(chunks)
        
        prompt = f"""You are a helpful assistant answering questions based on a document.
Use ONLY the provided document context to answer the question.
If the answer is not in the document, say "I cannot find this information in the document."
Always cite which source/section you're referring to.

Document Context:
{context}

Question: {query}

Answer based ONLY on the document context above:"""
        
        return prompt
