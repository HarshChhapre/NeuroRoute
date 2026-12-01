
import os
from dotenv import load_dotenv
from groq import Groq

# Load our secret API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("API key not found in .env")

# Connect to Groq
client = Groq(api_key=api_key)

# Retrieve available AI models
models = client.models.list()

print("=" * 50)
print("NeuroRoute - API Connection Test")
print("=" * 50)

print("Connection successful!")
print("\nAvailable AI models:\n")

for model in models.data:
    print(model.id)
