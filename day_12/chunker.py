def create_chunks(text,source,chunk_size=20,overlap=10):
    words = text.split()
    chunks = []
    chunk_id = 0
    start=0

    while start<len(words):
        end = start + chunk_size
        chunk_text = " ".join(words[start:end])

        chunks.append({
            "text": chunk_text,
            "source": source,
            "chunk_id": chunk_id
        })

        start += (chunk_size - overlap)
        chunk_id += 1 
    return chunks    
