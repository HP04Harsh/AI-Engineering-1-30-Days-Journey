import os
from dotenv import load_dotenv
import groq
from cache import SemanticRAGCache
from retriver import (
    build_knowledge_index,
    load_documents,
    retrieve_best_document,
)

load_dotenv()

client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))
model_name = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

# Semantic response cache (repeated ya similar queries ke liye)
cache = SemanticRAGCache(cache_file="rag_cache.json", threshold=0.92)

messages = [
    {"role": "system", "content": "You are a helpful agent."}
]

print("=" * 40)
print("          MY AI ASSISTANT (GROQ)        ")
print("=" * 40)

print("\n[Indexing] Loading knowledge base...")
docs = load_documents("knowledge")
print(f"[Indexing] Loaded {len(docs)} documents.")

print("[Indexing] Generating vector embeddings...")
doc_vectors = build_knowledge_index(docs)
print("[Indexing] Knowledge base ready!\n")

print("=" * 60)
print("     LOCAL RAG ASSISTANT POWERED BY GROQ & FAST-EMBED     ")
print("=" * 60)
print("Ask questions about your documents (or type 'quit' to exit).\n")

while True:
    user_query = input("You:  ").strip()

    if user_query.lower() in ("exit", "quit"):
        print("AI: Goodbye! Have a great day!")
        break

    if not user_query:
        continue

    # 1. Pehle semantic cache check karo
    cached = cache.get(user_query)
    if cached:
        print(
            f"\n[Cache Hit] Matched: '{cached['query']}' "
            f"(Sim: {cached['cache_score']:.4f}, Source: {cached['doc_name']})"
        )
        print(f"GenAI Cache Answer: {cached['answer']}\n")
        messages.append({"role": "user", "content": user_query})
        messages.append({"role": "assistant", "content": cached["answer"]})
        continue

    # 2. Cache miss -> RAG retrieval + Groq LLM call
    doc_name, context, score = retrieve_best_document(
        user_query, docs, doc_vectors
    )
    print(f"\n[System Log] Retrieved: '{doc_name}' (Score: {score:.4f})")

    augmented_prompt = f"""You are a precise AI assistant. Answer the user's question using ONLY the provided context below.
If the answer cannot be found in the context, reply strictly: "I do not have information on that topic in my knowledge base."

Context:
\"\"\"{context}\"\"\"

Question:
{user_query}
"""

    messages.append({"role": "user", "content": user_query})

    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {
                "role": "system",
                "content": "You are a grounded assistant that never hallucinates.",
            },
            {"role": "user", "content": augmented_prompt},
        ],
    )

    ai_message = response.choices[0].message.content
    messages.append({"role": "assistant", "content": ai_message})

    # 3. Naya response cache mein save karo
    cache.set(user_query, ai_message, doc_name)

    print(f"GenAI: {ai_message}\n")