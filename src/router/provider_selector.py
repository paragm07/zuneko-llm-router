from src.providers.groq_provider import GroqProvider
from src.providers.gemini_provider import GeminiProvider
from src.providers.mock_provider import MockProvider


class ProviderSelector:
    def __init__(self):
        # Initialize providers
        self.providers = {
            "groq": GroqProvider(),
            "gemini": GeminiProvider(),
            "mock": MockProvider()
        }

    def get_provider_chain(self, analysis: dict):
        """
        Return provider chain for failover.
        """
        complexity = analysis["complexity"]

        if complexity == "simple":
            return [
                self.providers["mock"],
                self.providers["gemini"],
                self.providers["groq"]
            ]

        elif complexity == "moderate":
            return [
                self.providers["gemini"],
                self.providers["groq"],
                self.providers["mock"]
            ]

        elif complexity in ["complex", "reasoning"]:
            return [
                self.providers["groq"],
                self.providers["gemini"],
                self.providers["mock"]
            ]

        return [self.providers["mock"]]
