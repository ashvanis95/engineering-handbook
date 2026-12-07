from openai import OpenAI

from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Initialize the OpenAI client
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)


response = client.embeddings.create(
    model=os.getenv("EMBEDDING_MODEL"),
    input="Python is a programming language",
)

embedding = response.data[0].embedding
print(type(embedding))
print(len(embedding))
print(embedding)