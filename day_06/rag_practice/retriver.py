from pathlib import Path
from embedding import create_embedding
from similarity import cosine_similarity

def load_documents(folder_path: str = "knowledge") -> dict[str, str]:
      documents = {}
      folder = Path(folder_path)

      for file_path in folder.glob("*.txt"):
          documents[file_path.name] = file_path.read_text(encoding="utf-8")

      return documents

def build_knowledge_index(documents: dict[str, str]) -> dict[str, list[float]]:
    doc_embeddings = {}
    for filename, content in documents.items():
        doc_embeddings[filename] = create_embedding(content)
    return doc_embeddings          

def retriever_best_document(query: str, documents: dict[str, str], doc_vectors: dict[str, list[float]]) -> tuple[str, str, float]:
    query_vector = create_embedding(query)
    best_doc_name = None
    best_doc_content = None
    best_score = -1.0

    for doc_name, doc_vector in doc_vectors.items():
        score = cosine_similarity(query_vector, doc_vector)
        if score > best_score:
            best_score = score
            best_doc_name = doc_name
            best_doc_content = documents[doc_name]

    return best_doc_name, best_doc_content, best_score   


