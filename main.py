# import asyncio
# import os

# from dotenv import load_dotenv

# from openai import AsyncOpenAI
# from google import genai
# from groq import AsyncGroq
# from google.genai import types

# load_dotenv()

# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
# GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
# GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# openai_client = AsyncOpenAI(api_key=OPENAI_API_KEY)

# gemini_client = genai.Client(api_key=GEMINI_API_KEY)

# groq_client = AsyncGroq(
#     api_key=os.getenv("GROQ_API_KEY")
# )

# # openrouter_client = AsyncOpenAI(
# #     api_key=OPENROUTER_API_KEY,
# #     base_url="https://openrouter.ai/api/v1"
# # )

# print("All clients initialized successfully")

# async def ask_openai(question: str):
#     response = await openai_client.responses.create(
#         model="gpt-4.1-mini",
#         input=question
#     )
#     return response.output_text

# async def ask_gemini(question: str):

#     response = gemini_client.models.generate_content(
#         model="gemini-2.5-flash",
#         contents=question
#     )

#     return response.text
# # async def ask_claude(question: str):

# #     response = await openrouter_client.chat.completions.create(
# #         model="anthropic/claude-3-haiku",
# #         messages=[
# #             {
# #                 "role": "user",
# #                 "content": question
# #             }
# #         ]
# #     )
# async def ask_groq(question: str):

#     response = await groq_client.chat.completions.create(
#         model="llama-3.3-70b-versatile",
#         messages=[
#             {
#                 "role": "user",
#                 "content": question
#             }
#         ]
#     )

#     return response.choices[0].message.content

# async def judge_answers(question, openai_answer, gemini_answer, groq_answer):

#     prompt = f"""
# You are an expert AI evaluator.

# Question:
# {question}

# Answer 1 (OpenAI):
# {openai_answer}

# Answer 2 (Gemini):
# {gemini_answer}

# Answer 3 (Groq):
# {groq_answer}

# Task:
# 1. Compare all three answers.
# 2. Identify which two answers are the most similar in meaning and correctness.
# 3. Generate one final, improved answer by combining the strengths of those answers.
# 4. Return only the final answer.
# """

#     response = await openai_client.responses.create(
#         model="gpt-4.1-mini",
#         input=prompt
#     )

#     return response.output_text

# async def main():
#     question = input("Ask something: ")

#     # openai_answer = await ask_openai(question)

#     # gemini_answer = await ask_gemini(question)

#     # # claude_answer = await ask_claude(question)
    
#     # groq_answer = await ask_groq(question)
    
#     openai_answer, gemini_answer, groq_answer = await asyncio.gather(
#         ask_openai(question),
#         ask_gemini(question),
#         ask_groq(question)
# )
    
#     print("\n==============================")
#     print("OPENAI")
#     print("==============================")
#     print(openai_answer)

#     print("\n==============================")
#     print("GEMINI")
#     print("==============================")
#     print(gemini_answer)

#     print("\n==============================")
#     print("GROQ")
#     print("==============================")
#     print(groq_answer)
    
#     final_answer = await judge_answers(
#     question,
#     openai_answer,
#     gemini_answer,
#     groq_answer
# )

#     print("\n==============================")
#     print("FINAL ANSWER")
#     print("==============================")
#     print(final_answer)
    
# if __name__ == "__main__":
#     asyncio.run(main())
    
    
    
    
    
import asyncio

from providers.openai_provider import ask as ask_openai
from providers.gemini_provider import ask as ask_gemini
from providers.groq_provider import ask as ask_groq

from judge import judge

from utils.timer import start,stop
from utils.guardrails import validate
from utils.logger import log


async def main():
    
    print("\n" + "=" * 60)
    print("MULTI AI ORCHESTRATOR")
    print("=" * 60)

    question = input("\nAsk your question: ")

    validate(question)

    s=start()

    log("Sending request to all LLMs")

    results = await asyncio.gather(
        ask_openai(question),
        ask_gemini(question),
        ask_groq(question),
        return_exceptions=True
)

    openai, gemini, groq = results

    if isinstance(openai, Exception):
        openai = f"Error from OpenAI : {openai}"

    if isinstance(gemini, Exception):
        gemini = f"Error from GEMINI : {gemini}"

    if isinstance(groq, Exception):
        groq = f"Error FROM GROQ : {groq}"

    log("Responses received from all the models.")
    
    answers = []

    if not openai.startswith("Error"):
        answers.append(openai)

    if not gemini.startswith("Error"):
        answers.append(gemini)

    if not groq.startswith("Error"):
        answers.append(groq)

    if len(answers) >= 2:
        final = await judge(
            question,
            openai,
            gemini,
            groq
    )
    else:
        final = "Unable to generate the final answer because multiple providers failed."

    print("\n" + "=" * 60)
    print("QUESTION")
    print("=" * 60)
    print(question)

    print("\n" + "=" * 60)
    print("OPENAI")
    print("=" * 60)
    print(openai)

    print("\n" + "=" * 60)
    print("GEMINI")
    print("=" * 60)
    print(gemini)

    print("\n" + "=" * 60)
    print("GROQ")
    print("=" * 60)
    print(groq)

    print("\n" + "=" * 60)
    print("FINAL SYNTHESIZED ANSWER")
    print("=" * 60)
    print(final)

    print("\n" + "=" * 60)
    print(f"Total Execution Time : {stop(s)} sec")
    print("=" * 60)

if __name__=="__main__":

    asyncio.run(main())