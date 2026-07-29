import json


def parse_ai_response(response: str):
    """
    Parses AI response into a Python dictionary.
    Raises a ValueError if the response is not valid JSON.
    """
    try:
        return json.loads(response)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid AI JSON response: {e}")