import os
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GEMINI_API_KEY")

print("Loaded:", key is not None)
print("Starts with:", key[:6] if key else "None")
print("Length:", len(key) if key else 0)