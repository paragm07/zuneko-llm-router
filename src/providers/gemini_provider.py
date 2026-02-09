import random
import time
from .base import BaseProvider


class GeminiProvider(BaseProvider):
    def __init__(self):
        super().__init__("gemini")

    def generate(self, prompt: str) -> dict:
        latency = random.randint(300, 900)
        time.sleep(latency / 1000)

        return {
            "provider": self.name,
            "text": f"Gemini simulated response to: {prompt}",
            "tokens_in": len(prompt.split()),
            "tokens_out": 25,
            "latency_ms": latency,
            "cost": 0.0015
        }
