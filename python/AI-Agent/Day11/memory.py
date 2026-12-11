import os
from dotenv import load_dotenv

import json
import sqlite3
import numpy as np
from openai import OpenAI

from similarity import cosine_similarity

# load config
load_dotenv()

DATABASE = "memory.db"

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

def create_database():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    cursor.execute("""
       CREATE TABLE IF NOT EXISTS memories(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_message TEXT,
        assistant_message TEXT,
        embedding TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()

def create_embedding(text):
    response = client.embeddings.create(
        model=os.getenv("EMBEDDING_MODEL"),
        input=text
    )

    return response.data[0].embedding

def save_memory(user_message, assistant_message):
    text = user_message+"\n"+assistant_message
    embedding = create_embedding(text)
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    cursor.execute(
        """
        INSERT INTO memories(user_message, assistant_message, embedding)
        VALUES(?,?,?)
        """,
        (user_message, assistant_message, json.dumps(embedding))
    )
    connection.commit()
    connection.close()

def search_semantic_memories(query, top_k=3, threshold=0.20):
    query_embedding = create_embedding(query)
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    cursor.execute(
        """
        SELECT user_message, assistant_message, embedding, created_at FROM memories
        """
    )

    rows = cursor.fetchall()
    connection.close()

    results = []

    for (user_message, assistant_message, embedding, created_at) in rows:
        memory_embedding = json.loads(embedding)
        score = cosine_similarity(
            query_embedding,
            memory_embedding
        )

        if score >= threshold:
            results.append({
                "user_message": user_message,
                "assistant_message": assistant_message,
                "created_at": created_at,
                "score": score
            })

        results.sort(key=lambda item:item["score"], reverse=True)

    return results[:top_k]


