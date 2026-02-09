from groq import Groq
from .base import BaseProvider
from src.config import config




import time

class GroqProvider(BaseProvider):
    def __init__(self):
        super().__init__("groq")
        self.client = Groq(api_key=config.GROQ_API_KEY)

    def generate(self, prompt: str) -> dict:
        start = time.time()

        chat = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",

            messages=[{"role": "user", "content": prompt}]
        )

        end = time.time()

        text = chat.choices[0].message.content

        return {
            "provider": self.name,
            "text": text,
            "tokens_in": len(prompt.split()),
            "tokens_out": len(text.split()),
            "latency_ms": int((end - start) * 1000),
            "cost": 0.002
        }
