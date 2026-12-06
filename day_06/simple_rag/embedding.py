from fastembed import TextEmbedding

embedding_model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5")

def create_embedding(context):
    embedding = list(embedding_model.embed([context]))
    return embedding[0].tolist()

if __name__ == "__main__":
    sample_vec = create_embedding("Python is awesome")
    print(f"Embedding generated successfully!")
    print(f"Data type: {type(sample_vec)}")
    print(f"Vector Dimensions: {len(sample_vec)}")   
    