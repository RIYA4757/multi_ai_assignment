from config import openai_client
from prompts import SYSTEM_PROMPT

async def ask(question):

    prompt = f"""
{SYSTEM_PROMPT}

Question

{question}
"""

    response = await openai_client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return response.output_text