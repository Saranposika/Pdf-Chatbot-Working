"""
Simple Embedding Module
Converts text to vectors for similarity search
"""

import numpy as np
from typing import List

class SimpleEmbedding:
    """
    Simple embedding using TF-IDF like approach
    Works without external dependencies
    """
    
    def __init__(self, vocab_size: int = 1000):
        """
        Initialize embeddings
        
        Args:
            vocab_size: Size of vocabulary
        """
        self.vocab_size = vocab_size
        self.word_to_idx = {}
        self.idx = 0
    
    def _tokenize(self, text: str) -> List[str]:
        """
        Simple tokenization
        
        Args:
            text: Text to tokenize
            
        Returns:
            List of tokens
        """
        # Convert to lowercase and split by whitespace
        text = text.lower()
        tokens = text.split()
        
        # Remove punctuation
        tokens = [t.strip('.,!?;:') for t in tokens]
        
        return tokens
    
    def _build_vocab(self, texts: List[str]) -> None:
        """
        Build vocabulary from texts
        
        Args:
            texts: List of texts to build vocab from
        """
        unique_words = set()
        for text in texts:
            tokens = self._tokenize(text)
            unique_words.update(tokens)
        
        # Create word to index mapping
        for word in sorted(unique_words):
            if self.idx < self.vocab_size:
                self.word_to_idx[word] = self.idx
                self.idx += 1
    
    def embed(self, texts: List[str]) -> np.ndarray:
        """
        Create embeddings for texts
        
        Args:
            texts: List of texts to embed
            
        Returns:
            Numpy array of embeddings (n_texts, vocab_size)
        """
        # Build vocabulary if not exists
        if not self.word_to_idx:
            self._build_vocab(texts)
        
        embeddings = []
        
        for text in texts:
            tokens = self._tokenize(text)
            
            # Create vector
            vector = np.zeros(self.vocab_size)
            
            # Count word frequencies
            for token in tokens:
                if token in self.word_to_idx:
                    idx = self.word_to_idx[token]
                    vector[idx] += 1
            
            # Normalize
            norm = np.linalg.norm(vector)
            if norm > 0:
                vector = vector / norm
            
            embeddings.append(vector)
        
        return np.array(embeddings)
    
    @staticmethod
    def cosine_similarity(vec1: np.ndarray, vec2: np.ndarray) -> float:
        """
        Calculate cosine similarity between two vectors
        
        Args:
            vec1: First vector
            vec2: Second vector
            
        Returns:
            Similarity score (0-1)
        """
        dot_product = np.dot(vec1, vec2)
        norm1 = np.linalg.norm(vec1)
        norm2 = np.linalg.norm(vec2)
        
        if norm1 == 0 or norm2 == 0:
            return 0.0
        
        return dot_product / (norm1 * norm2)
