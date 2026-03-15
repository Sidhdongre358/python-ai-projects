import os




# ✅ Using python-dotenv (most common approach)
# First: pip install python-dotenv

from dotenv import load_dotenv
load_dotenv()                          # reads from .env file

api_key = os.getenv("GROQ_API_KEY")   # now it's available!

print(api_key)

