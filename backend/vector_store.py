import requests
from typing import List, Dict
from .config import config

class VectorStore:
    """Manage the vector database and retrieval operations."""

    def __init__(self):
        self.api_key = config.OPENAI_API_KEY
        self.model = config.EMBEDDING_MODEL
        self.collection: List[Dict[str, object]] = []

    def _require_api_key(self) -> None:
        if not self.api_key:
            raise RuntimeError('OPENAI_API_KEY is required for generating embeddings.')

    def reset(self) -> None:
        self.collection = []

    def _get_embedding(self, text: str) -> List[float]:
        self._require_api_key()
        response = requests.post(
            'https://api.openai.com/v1/embeddings',
            headers={
                'Authorization': f'Bearer {self.api_key}',
                'Content-Type': 'application/json',
            },
            json={
                'model': self.model,
                'input': text,
            },
            timeout=30,
        )
        response.raise_for_status()
        data = response.json()
        return data['data'][0]['embedding']

    def _cosine_similarity(self, a: List[float], b: List[float]) -> float:
        dot = sum(x * y for x, y in zip(a, b))
        norm_a = sum(x * x for x in a) ** 0.5
        norm_b = sum(y * y for y in b) ** 0.5
        if norm_a == 0 or norm_b == 0:
            return 0.0
        return dot / (norm_a * norm_b)

    def add_documents(self, chunks: List[str]) -> None:
        if not chunks:
            return

        self.reset()
        for index, text in enumerate(chunks):
            embedding = self._get_embedding(text)
            self.collection.append({
                'id': f'chunk_{index + 1}',
                'text': text,
                'embedding': embedding,
            })

    def query(self, question: str, top_k: int = 3) -> Dict[str, list]:
        if not question or not self.collection:
            return {'documents': [], 'metadatas': [], 'distances': []}

        query_embedding = self._get_embedding(question)
        scored = []
        for entry in self.collection:
            score = self._cosine_similarity(query_embedding, entry['embedding'])
            scored.append((score, entry))

        scored.sort(key=lambda item: item[0], reverse=True)
        top_hits = scored[:top_k]

        documents = [entry['text'] for score, entry in top_hits]
        metadatas = [{'source': entry['id']} for score, entry in top_hits]
        distances = [round(max(0.0, 1.0 - score), 6) for score, entry in top_hits]

        return {
            'documents': documents,
            'metadatas': metadatas,
            'distances': distances,
        }
