from pathlib import Path
from typing import List, Tuple
from .vector_store import InMemoryVectorStore, Document


class PolicyRetriever:
    def __init__(self, policies_dir: Path):
        self.store = InMemoryVectorStore()
        self._load_policies(policies_dir)

    def _load_policies(self, policies_dir: Path):
        for path in policies_dir.glob("*.md"):
            with path.open("r", encoding="utf-8") as f:
                text = f.read()
            self.store.add_document(doc_id=path.name, text=text)

    def retrieve(self, query: str, top_k: int = 3) -> List[Tuple[Document, float]]:
        return self.store.search(query, top_k=top_k)
