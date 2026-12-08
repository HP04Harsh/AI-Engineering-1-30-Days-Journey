import chromadb

client = chromadb.PersistentClient(path="./chroma.db")
collection = client.get_or_create_collection(name="documents")

def add_chunks(chunks):
    ids = []
    documents = []
    embeddings = []
    metadatas = []

    for c in chunks:
        ids.append(f"{c['source']}_{c['chunk_id']}") 
        documents.append(c["text"])                  
        embeddings.append(c["embedding"])    
        metadatas.append({"source": c["source"], "chunk_id": c["chunk_id"]}) 

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

def search(query_embedding, top_k=5):
    return collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )
