import asyncio
from openai import OpenAI
from dotenv import load_dotenv
import os
from mcp_client import *

# Load the config file
load_dotenv()

#Create AI client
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

def planner(use_question, available_tools):
    tool_descriptions = build_tool_description(available_tools)

    prompt = f"""
    You are an AI Planner
    Available Tools:{tool_descriptions}
    Instructions
    1. Select the best tool
    2. Reply ONLY with the tool name
    3. Do not explain
    User Request:{use_question}
    """

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[{
            "role":"user",
            "content":prompt
        }]
    )

    tool_name = response.choices[0].message.content

    return tool_name.strip()

def generate_response(user_req, tool_result):
    prompt = f"""
    You are a Teacher
    The user asked:{user_req}
    The tool returned:{tool_result}
    Answer the more naturally in simple and sort.
    """

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[{
            "role":"user",
            "content":prompt
        }]
    )

    return response.choices[0].message.content



async def main():
    # step 1 : connect to mcp server
    client = await connect()
    # step 2: fetch all tools
    available_tools = await discover_tools(client)
    print()
    print("Avaliable tools:")
    print("----------------")
    for tool in available_tools:
        print(tool.name)
    print("----------------")

    # step 3: Planner: Take the user input(Question). create tool descriptions for each tool, Then create a prompt by combining user input and Tool description and give this prompt to Ollama.
    user_inpt = input("\n User:")
    tool_name = planner(user_inpt, available_tools)
    print("Planner selected", tool_name)

    tool_result = await execute_tool(client, tool_name)

    print("Tool result", tool_result)

    final_answer = generate_response(
        user_inpt,
        tool_result
    )

    print("\n AI:", final_answer)





if __name__ == "__main__":
    asyncio.run(main())