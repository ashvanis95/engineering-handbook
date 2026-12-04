import os
from openai import OpenAI
from dotenv import load_dotenv
from shared.tools import extract_filename, read_file_content


# load env varaibles
load_dotenv()

# create ai client
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("=" * 40)
print("      My AI Assistant for Q&A")
print("=" * 40)

roles = {
    "1": "You are the AI agent whose main role is to read the file uploaded by the user and answer the questions asked by him related to that file",

    "2": "You are a senior Python developer. Explain programming concepts clearly and always include Python examples.",

    "3": "You are an experienced travel guide. Recommend places, food, transportation and travel tips.",

    "4": "You are a motivational coach. Encourage the user and give practical advice with a positive attitude.",

    "5": "You are a professional interviewer. Ask one interview question at a time and provide feedback after each answer."
}

print("\nChoose Your Assistant\n")

print("1. AI agent")
print("2. Python Expert")
print("3. Travel Guide")
print("4. Motivational Coach")
print("5. Interviewer")

choice = input("\nEnter your choice : ")

file = input("Please mention your file name : ")
file_name = extract_filename(file)
file_content = read_file_content(f"data/{file_name}")
messages = [
    {
        "role": "system",
        "content": f"""
            {roles.get(choice, "You are a helpful AI assistant.")}

            Answer all questions using only the information
            available in the document below.

            Do not use your own knowledge.

            If the answer is not available in the document,
            say "I couldn't find that information in the document."

            Document:
            {file_content}
        """
    }
]

while True:

    user_input = input("\nYou : ")

    if user_input.lower().strip() == "quit":
        print("\nAI : Goodbye!")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )

    ai_reply = response.choices[0].message.content

    print("\nAI :", ai_reply)

    messages.append({
        "role": "assistant",
        "content": ai_reply
    })



