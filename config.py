import os
from dotenv import load_dotenv
from openai import AsyncOpenAI
from google import genai
from groq import AsyncGroq

load_dotenv()

openai_client = AsyncOpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

gemini_client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

groq_client = AsyncGroq(
    api_key=os.getenv("GROQ_API_KEY")
)