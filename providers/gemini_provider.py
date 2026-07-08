from config import gemini_client
from prompts import SYSTEM_PROMPT

async def ask(question):

    prompt = f"""
{SYSTEM_PROMPT}

Question

{question}
"""

    response = gemini_client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text