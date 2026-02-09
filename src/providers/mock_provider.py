import random
import time
from .base import BaseProvider
from src.config import config


class MockProvider(BaseProvider):
    def __init__(self):
        super().__init__("mock")

    def generate(self, prompt: str) -> dict:
        latency = random.randint(200, 800)
        time.sleep(latency / 1000)

        return {
            "provider": self.name,
            "text": f"Mock response to: {prompt}",
            "tokens_in": len(prompt.split()),
            "tokens_out": 20,
            "latency_ms": latency,
            "cost": 0.001
        }
