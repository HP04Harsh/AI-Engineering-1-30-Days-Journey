import json
from pathlib import Path
from embedding import create_embedding
from similarity import cosine_similarity

class SemanticCache:
    def __init__(self,cache_file: str = "cache.json", threshold: float = 0.92):
        self.cache_file = Path(cache_file)
        self.threshold = threshold
        self.entries: list[dict] = []
        self._load()

    def _load(self):
        if self.cache_file.exists():
            self.entries = json.loads(self.cache_file.read_text(encoding="utf-8"))    

    def _save(self):
        self.cache_file.write_text(json.dumps(self.entries, indent=2), encoding="utf-8")        

    def get(self, query:str)-> dict | None:
        if not self.entries:
            return None

        query_vec = create_embedding(query)
        best_entry = None
        best_score = -1.0

        for entry in self.entries:
            score = cosine_similarity(query_vec, entry["vector"])
            if score > best_score:
                best_score = score
                best_entry = entry

        if best_entry and best_score >= self.threshold:
            return {**best_entry, "cache_score": best_score}
        return None

    def set(self, query: str, answer: str, doc_name: str):
        self.entries.append({
            "query": query,
            "vector": create_embedding(query),
            "answer": answer,
            "doc_name": doc_name,
        })
        self._save()                

