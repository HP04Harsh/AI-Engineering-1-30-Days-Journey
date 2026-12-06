from fastembed import TextEmbedding

embedding_model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5")

def  create_embedding(context):
    embedding = list(embedding_model.embed([context]))
    return embedding[0].tolist()    


if __name__ == "__main__":
    context = "This is a sample text for embedding."
    embedding = create_embedding(context)
    print("Embedding:", embedding)    