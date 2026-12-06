from pathlib import Path
from embedding import create_embedding
from similarity import cosine_similarity


def load_documents(folder_path: str = "knowledge") -> dict[str, str]:
    """Reads all .txt files in the given folder and returns a dict:

    { filename: file_content }
    """
    documents = {}
    folder = Path(folder_path)

    for file_path in folder.glob("*.txt"):
        documents[file_path.name] = file_path.read_text(encoding="utf-8")

    return documents


def build_knowledge_index(documents: dict[str, str]) -> dict[str, list[float]]:
    """Generates and caches embeddings for every document in the knowledge base."""
    doc_embeddings = {}
    for filename, content in documents.items():
        doc_embeddings[filename] = create_embedding(content)
    return doc_embeddings


def retrieve_best_document(query: str, documents: dict[str, str], doc_embeddings: dict[str, list[float]],) -> tuple[str, str, float]:
    """Finds the most relevant document using semantic search.

    Returns: (best_filename, best_content, similarity_score)
    """
    query_vector = create_embedding(query)

    best_score = -1.0
    best_doc_name = None

    for filename, doc_vector in doc_embeddings.items():
        score = cosine_similarity(query_vector, doc_vector)
        if score > best_score:
            best_score = score
            best_doc_name = filename

    if best_doc_name is None:
        return "None", "No relevant content found.", 0.0

    return best_doc_name, documents[best_doc_name], best_score