"""Lightweight TF-IDF retrieval over the supplied travel guide."""
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def split_into_chunks(text: str, chunk_size: int = 650) -> list[str]:
    cleaned = re.sub(r"\s+", " ", text).strip()
    if not cleaned:
        return []
    return [cleaned[index:index + chunk_size] for index in range(0, len(cleaned), chunk_size)]


class GuideRetriever:
    """Retrieve relevant guide chunks using TF-IDF cosine similarity."""
    def __init__(self, text: str):
        self.chunks = split_into_chunks(text)
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.vectors = self.vectorizer.fit_transform(self.chunks) if self.chunks else None

    def search(self, query: str, top_k: int = 3) -> list[str]:
        if self.vectors is None or not query.strip():
            return []
        query_vector = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vector, self.vectors)[0]
        ranked = scores.argsort()[::-1][:top_k]
        return [self.chunks[index] for index in ranked if scores[index] > 0]
