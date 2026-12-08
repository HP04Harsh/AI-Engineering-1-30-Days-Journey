import os
from pathlib import Path
import groq
from dotenv import load_dotenv
from advance_rag import build_rag, retrieve

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL")

def generate_answer(query, results):
    context = "\n\n".join([r["text"] for r in results])

    prompt = f"""
Answer the user's question using ONLY the provided context below.
If the answer is not in the context, strictly say: "Information is not available in the provided context."

Context:
{context}

Question: {query}
"""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    return response.choices[0].message.content.strip()

def main():
    doc_path = Path("documents/python.txt")
    text = doc_path.read_text(encoding="utf-8")

    print("⚙️ Building Advanced RAG Knowledge Base...")
    build_rag(text, source="python.txt")
    print("✅ Advanced RAG is Ready!\n")

    # 3. Question-Answer Loop
    while True:
        query = input("\n💬 Ask a question (or type 'exit'): ")
        if query.lower() in ["exit", "quit"]:
            break

        results = retrieve(query, top_k=5)

        print("📄 Sources used:", [f"{r['source']} (Chunk {r['chunk_id']}, Score: {r['rerank_score']})" for r in results])

        answer = generate_answer(query, results)
        print("\n🤖 RAG Answer:\n", answer)
        print("-" * 50)

if __name__ == "__main__":
    main()