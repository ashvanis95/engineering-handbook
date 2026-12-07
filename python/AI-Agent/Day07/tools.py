from datetime import datetime
import random
import secrets
import string
import re

def get_current_time():
    """Returns current date and time."""
    return datetime.now().strftime("%d-%m-%y %I:%M:%S %p")


def get_random_number(max_value: int):
    """Returns a random number between 1 and max_value."""
    return random.randint(1, max_value)


def generate_password():
    """Generates a random password of length 12."""
    return ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(12))

def read_file(filename):

    try:

        with open(filename, "r") as file:

            return file.read()

    except FileNotFoundError:

        return "Error: File not found."

def read_file_content(filename):

    try:

        with open(filename, "r") as file:

            return file.read()

    except FileNotFoundError:

        return "Error: File not found."


def extract_filename(user_input):
    pattern = r"[\w.-]+\.(?:txt|pdf)\b"

    match = re.search(
        pattern,
        user_input,
        re.IGNORECASE
    )

    return match.group() if match else None
    
    
    

    