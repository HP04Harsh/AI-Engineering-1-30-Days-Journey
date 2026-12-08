from fastembed import TextEmbedding

print("⏳ Loading TextEmbedding model...")
embed_model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5")

def create_embedding(text):
    vector = list(embed_model.embed([text]))[0]
    return vector.tolist()

def embed_chunks(chunks):
    embedded_chunks = []
    for chunk in chunks:
        vector = create_embedding(chunk["text"])
        
        embedded_chunks.append({
            "text": chunk["text"],
            "source": chunk["source"],
            "chunk_id": chunk["chunk_id"],
            "embedding": vector
        })
    return embedded_chunks