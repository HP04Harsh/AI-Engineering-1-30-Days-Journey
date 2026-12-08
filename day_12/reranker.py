import os
import re
import groq
from dotenv import load_dotenv

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL")

def rerank(query, candidates, top_k=3):
    scored_candidates = []

    for c in candidates:
        prompt = f"""
        You are a document relevance evaluator. 
        User Query: {query}
        Document Chunk: {c['text']}

       Give a relevance score from 0 to 100 based on how well the document answers the query.
       Return ONLY the number.
       """
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )
        score_text = response.choices[0].message.content.strip()

        numbers = re.findall(r"\d+", score_text)
        score = float(numbers[0]) if numbers else 0.0

        scored_candidates.append({**c, "rerank_score": score})

    scored_candidates.sort(key=lambda x: x["rerank_score"], reverse=True)

    return scored_candidates[:top_k]