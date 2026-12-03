from tools import get_date_time, get_random_number, generate_password 

def execute_tool(user_input):
    if "time" in user_input.lower():
        return get_date_time()
    elif "dice" in user_input.lower():
        return get_random_number()
    elif "password" in user_input.lower():
        return generate_password()
    else:
        return ""