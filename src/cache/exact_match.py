class ExactMatchCache:
    def __init__(self):
        # Simple in-memory cache
        self.cache = {}

    def get(self, prompt: str):
        """
        Return cached response if exists.
        """
        return self.cache.get(prompt)

    def set(self, prompt: str, response: str):
        """
        Store response in cache.
        """
        self.cache[prompt] = response
