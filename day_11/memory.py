import sqlite3
import json
import os
import math
from fastembed import TextEmbedding
from dotenv import load_dotenv

load_dotenv()
emb_client = TextEmbedding()
DB_FILE="confidential.db"

def create_database():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS memories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_message TEXT,
        assistant_message TEXT,
        embedding TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    ) 

        """
    )

    conn.commit()
    conn.close()

def create_embedding(text):
    try:
      vector = next(emb_client.embed([text]))
      return vector.tolist()
    except:
      print(f"Embedding error: {e}")
      return []  

def cosine_similarity(a,b):
    dot_product = sum(a*b for a,b in zip(a,b))
    mag1 = math.sqrt(sum(a**2 for a in a))
    mag2 = math.sqrt(sum(b**2 for b in b))
    
    if mag1==0 and mag2==0:
        return 0.0

    return dot_product/(mag1*mag2)


def save_memory(user_msg,ass_msg):
    full_text = f"User: {user_msg} Assistant: {ass_msg}"
    emb = create_embedding(full_text)

    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute("INSERT INTO memories (user_message, assistant_message, embedding) VALUES (?, ?, ?)",
        (user_msg, ass_msg, json.dumps(emb)))
    conn.commit()
    conn.close()    

def save_semantic_memory(fact):
    emb = create_embedding(fact)
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO memories (user_message, assistant_message, embedding) VALUES (?, ?, ?)",
        (fact, "", json.dumps(emb))
    )
    conn.commit()
    conn.close()    

def search_semantic_memories(query, top_k=3, threshold=0.3):
    query_emb = create_embedding(query)

    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT user_message, assistant_message, embedding FROM memories")
    rows = cursor.fetchall() 
    conn.close()

    results = []
    for user_msg, asst_msg, emb_str in rows:
        stored_emb = json.loads(emb_str) 
        score = cosine_similarity(query_emb, stored_emb)

        if score >= threshold:
            text = user_msg if not asst_msg else f"User said: {user_msg} | Assistant said: {asst_msg}"
            results.append({"memory": text, "score": score})

    results.sort(key=lambda x: x["score"], reverse=True)
    
    return [r["memory"] for r in results[:top_k]]