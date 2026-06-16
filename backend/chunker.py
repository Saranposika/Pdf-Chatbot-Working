import re
from typing import List

class Chunker:
    """Split long PDF text into smaller, semantic chunks."""

    def __init__(self, chunk_size: int = 700, chunk_overlap: int = 150):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def chunk_text(self, text: str) -> list[str]:
        if not text:
            return []

        text = text.replace('\r', ' ')
        tokens = text.split()
        if not tokens:
            return []

        chunks: List[str] = []
        start = 0
        window = self.chunk_size
        step = self.chunk_size - self.chunk_overlap
        while start < len(tokens):
            end = min(start + window, len(tokens))
            chunks.append(' '.join(tokens[start:end]))
            if end == len(tokens):
                break
            start += max(1, step)

        return chunks
