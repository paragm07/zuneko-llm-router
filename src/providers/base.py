from abc import ABC, abstractmethod

class BaseProvider(ABC):
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def generate(self, prompt: str) -> dict:
        """
        Must return:
        {
            provider: str,
            text: str,
            tokens_in: int,
            tokens_out: int,
            latency_ms: int,
            cost: float
        }
        """
        pass
