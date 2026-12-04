from .tools import get_date_time, get_random_number, generate_password, read_file
import re

def execute_tool(user_input):
    if "time" in user_input.lower():
        return get_date_time()
    elif "dice" in user_input.lower():
        return get_random_number()
    elif "password" in user_input.lower():
        return generate_password()
    elif "summarise" in user_input.lower() or "read" in user_input.lower():
        file_name = re.findall(r"\w+\.\w+", user_input)
        return read_file(f"data/{file_name}")
    else:
        return ""