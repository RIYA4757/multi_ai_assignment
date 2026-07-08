# Multi AI Self-Consistency Answer Engine

A CLI-based Python application that queries multiple Large Language Models (LLMs) simultaneously and generates a single high-quality refined answer using the self-consistency technique.

## Demo

Bleow is a sample execution of this CLI based application.

![Demo] (demo/demo.png)

## Project Overview

This project demonstrates how multiple AI models can work together to produce a better response. Instead of depending on a single model, the application sends the same question to OpenAI, Gemini, and Groq in parallel. Their responses are then analyzed by a judge model, which compares them and generates one final synthesized answer.

The project is built using asynchronous programming to reduce response time and follows a modular architecture for better code organization and maintainability.

---

## Features

- Accepts user questions through a simple Command Line Interface (CLI)
- Sends the same prompt to multiple AI models simultaneously
- Uses asynchronous API calls (`asyncio.gather`) for parallel execution
- Integrates three different AI providers:
  - OpenAI (GPT-4.1 Mini)
  - Google Gemini 2.5 Flash
  - Groq (Llama 3.3 70B Versatile)
- Uses prompt engineering to guide the models toward concise and consistent responses
- Implements the Self-Consistency technique by comparing multiple AI responses
- Generates a single final synthesized answer using a judge model
- Includes some basic guardrails for validating user input
- Logs important execution steps
- Measures total execution time
- Uses a modular folder structure for clean and reusable code
- Stores API keys securely using environment variables

---

## Tech Stack

- Python 3.12
- Asyncio
- OpenAI SDK
- Google GenAI SDK
- Groq SDK
- python-dotenv

---

## Project Structure

```
multi_ai_assignment/
│
├── providers/
│   ├── openai_provider.py
│   ├── gemini_provider.py
│   ├── groq_provider.py
│   └── __init__.py
│
├── utils/
│   ├── guardrails.py
│   ├── logger.py
│   └── timer.py
│
├── config.py
├── prompts.py
├── judge.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## How It Works

1. The user enters a question through the CLI.
2. The same question is sent simultaneously to OpenAI, Gemini, and Groq.
3. Each model generates its own response independently.
4. All responses are collected asynchronously.
5. A judge model compares the responses and identifies the strongest information.
6. A final synthesized answer is generated and displayed to the user.
7. The application also displays the total execution time.

---

## Self-Consistency Workflow

```
                User Question
                      │
                      ▼
         ┌────────────┼────────────┐
         ▼            ▼            ▼
     OpenAI       Gemini        Groq
         │            │            │
         └────────────┼────────────┘
                      ▼
            Collect All Responses
                      ▼
              Judge / Evaluator
                      ▼
        Final Synthesized Answer
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/RIYA4757/multi_ai_assignment.git
```

Move into the project folder

```bash
cd multi_ai_assignment
```

Install the required packages

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your API keys

```
OPENAI_API_KEY=your_openai_key
GEMINI_API_KEY=your_gemini_key
GROQ_API_KEY=your_groq_key
```

---

## Run the Project

```bash
python main.py
```

---

## Sample Output

```
QUESTION

What is RAG?

OPENAI
...

GEMINI
...

GROQ
...

FINAL SYNTHESIZED ANSWER
...

Completed in 17.06 sec
```

---

## Future Enhancements

- Add support for more AI providers
- Integrate Retrieval-Augmented Generation (RAG)
- Implement automatic retry for failed API requests
- Maintain conversation history
- Add response quality scoring and retry mechanisms
- Build a web interface using Streamlit or React
- Support streaming responses

---

## Author

**Riya Paul**

System Engineer | Generative AI Enthusiast | Cloud & AI Integration