from chunker import create_chunks
from embeddings import embed_chunks, create_embedding
from chroma_store import add_chunks, search as chroma_search
from reranker import rerank


def keyword_score(query, text):
    query_words = set(query.lower().split()) 
    text_words = set(text.lower().split())  
    if not query_words:
        return 0.0
    matches = query_words & text_words       
    return len(matches) / len(query_words)  

def build_rag(text, source):
    chunks = create_chunks(text, source)          
    embedded_chunks = embed_chunks(chunks)        
    add_chunks(embedded_chunks)                   
    return embedded_chunks

def retrieve(query, top_k=5):
    query_emb = create_embedding(query)
    results = chroma_search(query_emb, top_k=top_k)

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    candidates = []
    for i in range(len(documents)):
        text = documents[i]
        meta = metadatas[i]
        dist = distances[i]

        sem_score = 1 / (1 + dist)
        kw_score = keyword_score(query, text)

        # HYBRID FORMULA: 70% Semantic + 30% Keyword
        combined_score = (0.7 * sem_score) + (0.3 * kw_score)

        candidates.append({
            "text": text,
            "source": meta["source"],
            "chunk_id": meta["chunk_id"],
            "combined_score": round(combined_score, 3)
        })

    candidates.sort(key=lambda x: x["combined_score"], reverse=True)
    print("\n🔍 Hybrid Search Candidates (Chunk IDs):", [c["chunk_id"] for c in candidates])

    best_results = rerank(query, candidates, top_k=3)
    print("🏆 Re-ranked Top 3 (Chunk IDs):", [r["chunk_id"] for r in best_results])

    return best_results