
import os
import json
import numpy as np
import redis
from sentence_transformers import SentenceTransformer


class SemanticCache:
    def __init__(self, threshold=0.95):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.threshold = threshold

        self.redis_client = redis.Redis(
            host=os.getenv("REDIS_HOST", "localhost"),
            port=6379,
            decode_responses=True
        )

    def get(self, question):
        query_embedding = self.model.encode(
            question,
            normalize_embeddings=True
        )

        for key in self.redis_client.scan_iter("cache:*"):
            stored_data = self.redis_client.get(key)

            if stored_data is None:
                continue

            entry = json.loads(stored_data)
            saved_embedding = np.array(entry["embedding"])

            similarity = np.dot(query_embedding, saved_embedding)

            if similarity >= self.threshold:
                return entry["answer"]

        return None

    def set(self, question, answer):
        embedding = self.model.encode(
            question,
            normalize_embeddings=True
        )

        entry = {
            "question": question,
            "answer": answer,
            "embedding": embedding.tolist()
        }

        key = f"cache:{abs(hash(question))}"
        self.redis_client.set(key, json.dumps(entry))
