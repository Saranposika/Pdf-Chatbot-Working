import requests
from typing import Optional
from .config import config

class LLMHandler:
    """Send prompts to Ollama first and Grok as a fallback."""

    def __init__(self):
        self.ollama_url = config.OLLAMA_API_URL
        self.ollama_model = config.OLLAMA_MODEL
        self.grok_key = config.GROK_API_KEY

    def ask_ollama(self, prompt: str, max_tokens: int = 512) -> Optional[str]:
        url = f'{self.ollama_url}/api/generate'
        payload = {
            'model': self.ollama_model,
            'prompt': prompt,
            'max_tokens': max_tokens,
            'temperature': 0.1,
        }

        try:
            response = requests.post(url, json=payload, timeout=30)
            response.raise_for_status()
            result = response.json()
            return result.get('response', '').strip() or None
        except Exception:
            return None

    def ask_grok(self, prompt: str, max_tokens: int = 512) -> Optional[str]:
        if not self.grok_key:
            return None

        url = 'https://api.x.ai/v1/chat/completions'
        headers = {
            'Authorization': f'Bearer {self.grok_key}',
            'Content-Type': 'application/json',
        }
        payload = {
            'model': 'grok-beta',
            'messages': [{'role': 'user', 'content': prompt}],
            'max_tokens': max_tokens,
            'temperature': 0.1,
        }

        try:
            response = requests.post(url, json=payload, headers=headers, timeout=30)
            response.raise_for_status()
            result = response.json()
            choices = result.get('choices', [])
            if choices and isinstance(choices[0], dict):
                return choices[0].get('message', {}).get('content', '').strip() or None
            return None
        except Exception:
            return None

    def generate_answer(self, question: str, chunks: list[str]) -> str:
        context = '\n\n'.join([f'Source {index + 1}:\n{chunk}' for index, chunk in enumerate(chunks)])
        prompt = (
            "You are a PDF assistant. Answer ONLY from the provided context. "
            "If the answer is not available, say 'The information is not present in the PDF'.\n\n"
            "Context:\n"
            f"{context}\n\n"
            f"Question: {question}\n\nAnswer:"
        )

        if config.FALLBACK_PROVIDER.lower() == 'grok':
            answer = self.ask_grok(prompt)
            if answer:
                return answer
        else:
            answer = self.ask_ollama(prompt)
            if answer:
                return answer
            answer = self.ask_grok(prompt)
            if answer:
                return answer

        return "The information is not present in the PDF"
