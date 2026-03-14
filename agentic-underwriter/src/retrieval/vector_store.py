from dataclasses import dataclass
from typing import List, Tuple
from collections import Counter
from .embedder import embed, cosine_similarity


@dataclass
class Document:
    doc_id: str
    text: str
    embedding: Counter


class InMemoryVectorStore:
    def __init__(self):
        self.docs: List[Document] = []

    def add_document(self, doc_id: str, text: str):
        emb = embed(text)
        self.docs.append(Document(doc_id=doc_id, text=text, embedding=emb))

    def search(self, query: str, top_k: int = 3) -> List[Tuple[Document, float]]:
        q_emb = embed(query)
        scored = []
        for doc in self.docs:
            score = cosine_similarity(q_emb, doc.embedding)
            scored.append((doc, score))
        scored.sort(key=lambda x: x[1], reverse=True)
        return scored[:top_k]
