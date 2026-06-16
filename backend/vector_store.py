import os
from typing import List, Dict
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
from .config import config

class VectorStore:
    """Manage the vector database and retrieval operations."""

    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.client = chromadb.Client(
            Settings(
                chroma_db_impl='duckdb+parquet',
                persist_directory=config.CHROMA_DB_DIR,
            )
        )
        self.collection_name = 'pdf_rag_chunks'
        self.collection = self._get_collection()

    def _get_collection(self):
        return self.client.get_or_create_collection(name=self.collection_name)

    def reset(self) -> None:
        try:
            self.client.delete_collection(name=self.collection_name)
        except Exception:
            pass
        self.collection = self._get_collection()

    def _embed_texts(self, texts: List[str]) -> List[List[float]]:
        embeddings = self.model.encode(texts, convert_to_numpy=True, normalize_embeddings=True)
        return [embedding.tolist() for embedding in embeddings]

    def add_documents(self, chunks: List[str]) -> None:
        if not chunks:
            return

        self.reset()
        embeddings = self._embed_texts(chunks)
        metadata = [{'source': f'chunk_{index + 1}'} for index, _ in enumerate(chunks)]
        ids = [f'chunk_{index + 1}' for index, _ in enumerate(chunks)]

        self.collection.add(
            documents=chunks,
            embeddings=embeddings,
            metadatas=metadata,
            ids=ids,
        )
        self.client.persist()

    def query(self, question: str, top_k: int = 3) -> Dict[str, list]:
        if not question:
            return {'documents': [], 'metadatas': [], 'distances': []}

        query_embedding = self._embed_texts([question])[0]
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            include=['documents', 'metadatas', 'distances'],
        )

        documents = results.get('documents', [[]])[0]
        metadatas = results.get('metadatas', [[]])[0]
        distances = results.get('distances', [[]])[0]

        return {
            'documents': documents,
            'metadatas': metadatas,
            'distances': distances,
        }
