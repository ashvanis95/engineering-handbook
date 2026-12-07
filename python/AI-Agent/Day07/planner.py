from openai import OpenAI
from dotenv import load_dotenv
import os
# Load environment variables from .env file
load_dotenv()

# Create OpenAI client
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)

def choose_tool(user_request):
    planner_prompt = f"""
    You are an AI planner.
    Available tools:
    1. get_current_time
        This tool returns the current date and time.
        Usage: get_current_time()

    2. get_random_number
        This tool returns a random number.
        Usage: get_random_number()
    
    3. generate_password
        This tool generates a password based on the requirements.
        Usage: generate_password()
    
    if no tool is required, return None 
    Retrun ONLY the tool name
    User Request: {user_request}   
    """
    
    choosen_tool = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {"role": "system", "content": planner_prompt},
            {"role": "user", "content": user_request},
        ]
    )
    tool_to_call = choosen_tool.choices[0].message.content.strip()
    return tool_to_call