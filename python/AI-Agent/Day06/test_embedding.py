from openai import OpenAI

from dotenv import load_dotenv
import os

from similarity import cosine_similarity

# Load environment variables from .env file
load_dotenv()

# Initialize the OpenAI client
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

sentence1 = "Python is programming language"
sentence2 = "Pizza is food."

emb1 = client.embeddings.create(
    model=os.getenv("EMBEDDING_MODEL"),
    input=sentence1
).data[0].embedding

emb2 = client.embeddings.create(
    model=os.getenv("EMBEDDING_MODEL"),
    input=sentence2
).data[0].embedding

# getting cosine similarity
score = cosine_similarity(emb1, emb2)
print("Similarity Score:", score)


def create_embeddings(content):
    embedding = client.embeddings.create(
        model=os.getenv("EMBEDDING_MODEL"),
        input=content
    ).data[0].embedding

    return embedding