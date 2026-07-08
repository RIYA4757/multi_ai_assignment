from config import openai_client
from prompts import JUDGE_PROMPT

async def judge(question, openai, gemini, groq):

    prompt = f"""
{JUDGE_PROMPT}

Question

{question}

OpenAI

{openai}

Gemini

{gemini}

Groq

{groq}
"""

    response = await openai_client.responses.create(

        model="gpt-4.1-mini",

        input=prompt
    )

    return response.output_text