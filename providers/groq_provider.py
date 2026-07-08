from config import groq_client
from prompts import SYSTEM_PROMPT

async def ask(question):

    prompt = f"""
{SYSTEM_PROMPT}

Question

{question}
"""

    response = await groq_client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content