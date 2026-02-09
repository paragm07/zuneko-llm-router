class RequestAnalyzer:
    def __init__(self):
        pass

    def estimate_tokens(self, text: str) -> int:
        """
        Rough token estimation.
        """
        return int(len(text.split()) * 1.3)

    def classify_complexity(self, text: str) -> str:
        """
        Simple heuristic-based complexity classification.
        """
        length = len(text.split())

        reasoning_keywords = [
            "analyze", "compare", "why", "how", "reason",
            "explain in detail", "step by step"
        ]

        if any(word in text.lower() for word in reasoning_keywords):
            return "reasoning"

        if length < 20:
            return "simple"
        elif length < 80:
            return "moderate"
        else:
            return "complex"

    def analyze(self, text: str) -> dict:
        tokens = self.estimate_tokens(text)
        complexity = self.classify_complexity(text)

        return {
            "tokens_estimated": tokens,
            "complexity": complexity
        }
