from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class SemanticCache:
    def __init__(self, similarity_threshold=0.6):
        self.prompts = []
        self.responses = []
        self.vectorizer = TfidfVectorizer()
        self.similarity_threshold = similarity_threshold

    def get(self, prompt: str):
        """
        Return a cached response if a similar prompt exists.
        """
        if not self.prompts:
            return None

        # Fit vectorizer on existing prompts + new prompt
        all_prompts = self.prompts + [prompt]
        vectors = self.vectorizer.fit_transform(all_prompts)

        # Last vector is the new prompt
        new_vector = vectors[-1]
        existing_vectors = vectors[:-1]

        similarities = cosine_similarity(new_vector, existing_vectors)[0]

        best_score = similarities.max()
        best_index = similarities.argmax()

        if best_score >= self.similarity_threshold:
            return self.responses[best_index]

        return None

    def set(self, prompt: str, response: str):
        """
        Store prompt and response in semantic cache.
        """
        self.prompts.append(prompt)
        self.responses.append(response)
