from openai import OpenAI
from dotenv import load_dotenv
import os

from planner import choose_tool
from tools import (
    get_current_time,
    generate_password,
    get_random_number
)

#load the env variables
load_dotenv()

# Initialize the OpenAI client
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("="*40)
print("     My AI Assistant")
print("="*40)

while True:
    user_input = input("\nYou : ")

    if user_input.lower() == 'quit':
        print("\n AI : Goodbye, Have a nice day!")
        break

    tool = choose_tool(user_input)

    if tool == "get_current_time":
        result = get_current_time()
    elif tool == "generate_password":
        result = generate_password()
    elif tool == "get_random_number":
        result = get_random_number()
    else:
        result = None

    prompt = f"""
        The user asked:{user_input}
        The tool returned:{result}
        Answer the user naturally.
    """

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {"role":"user", "content": prompt}
        ]
    )

    print("\nAI :", response.choices[0].message.content)




