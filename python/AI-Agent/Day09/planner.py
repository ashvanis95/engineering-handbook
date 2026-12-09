from openai import OpenAI
from dotenv import load_dotenv
import os

# Load config
load_dotenv()

# create client
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

def build_tool_description(tools):
    descriptions=""
    for tool in tools:
        descriptions +=f"""
        Tool:{tool.name}
        Description:{tool.description}
        """

    return descriptions

def planner(state, tools):
    tool_descriptions = build_tool_description(tools)
    prompt = f"""
    You are an AI Planner
    Your job is to decide ONLY the next action.
    User request:{state["user_request"]}
    Completed actions: {state["actions"]}
    Previous observations: {state["observations"]}
    Available tools: {tool_descriptions}
    Rules:
    1. Choose only ONE next action.
    2. Never repeat an action that has already been completed.
    3. Use the observation to decide what is still required.
    4. if the user's request has been completely satisfied return FINISH.
    5. Return ONLY the tool name or FINISh.
    6. Do not explain your answer.
    Next action:
    """

    response = client.chat.completions.create(
        model= os.getenv("MODEL"),
        messages=[
            {"role": "System", "content": "You are an AI planner."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content.strip()