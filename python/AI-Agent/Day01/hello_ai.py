from openai import OpenAI
from dotenv import load_dotenv
import os

# Load the environment variables
load_dotenv()

# Create a client that communicate with ollama server
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)

messages = [{
    "role": "user",
    "content": "Explain Python to a 12 year old kid in bullet points"
}]

# Send question to the model
response = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=messages
)

print("",response.choices[0].message.content)