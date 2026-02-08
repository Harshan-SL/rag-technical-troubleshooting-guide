import re
import math
from collections import Counter, defaultdict
from typing import List, Dict, Tuple


class SimpleTFIDF:
    """Simple TF-IDF implementation for text similarity"""

    def __init__(self):
        self.documents = []
        self.idf = {}
        self.vocab = set()

    def tokenize(self, text: str) -> List[str]:
        text = text.lower()
        return re.findall(r'\b\w+\b', text)

    def compute_tf(self, tokens: List[str]) -> Dict[str, float]:
        tf = Counter(tokens)
        total = len(tokens)
        return {term: count / total for term, count in tf.items()}

    def fit(self, documents: List[str]):
        self.documents = documents
        doc_freq = defaultdict(int)

        for doc in documents:
            tokens = set(self.tokenize(doc))
            self.vocab.update(tokens)
            for token in tokens:
                doc_freq[token] += 1

        n_docs = len(documents)
        self.idf = {
            term: math.log(n_docs / (freq + 1))
            for term, freq in doc_freq.items()
        }

    def transform(self, text: str) -> Dict[str, float]:
        tokens = self.tokenize(text)
        tf = self.compute_tf(tokens)

        return {
            term: tf_val * self.idf.get(term, 0.0)
            for term, tf_val in tf.items()
            if term in self.idf
        }

    def cosine_similarity(
        self,
        vec1: Dict[str, float],
        vec2: Dict[str, float]
    ) -> float:
        common = set(vec1) & set(vec2)
        if not common:
            return 0.0

        dot = sum(vec1[t] * vec2[t] for t in common)
        mag1 = math.sqrt(sum(v * v for v in vec1.values()))
        mag2 = math.sqrt(sum(v * v for v in vec2.values()))

        return dot / (mag1 * mag2) if mag1 and mag2 else 0.0

    def search(self, query: str, top_k: int = 3) -> List[Tuple[int, float]]:
        query_vec = self.transform(query)

        scores = []
        for idx, doc in enumerate(self.documents):
            doc_vec = self.transform(doc)
            score = self.cosine_similarity(query_vec, doc_vec)
            scores.append((idx, score))

        scores.sort(key=lambda x: x[1], reverse=True)
        return scores[:top_k]
