import os
import requests

from dotenv import load_dotenv


def get_openrouter_key():

    load_dotenv(".env")

    return os.getenv("OPENROUTER_API_KEY")


def reflection_decision(
        question,
        retrieved_context):

    api_key = get_openrouter_key()

    prompt = f"""
You are a research reviewer.

Question:
{question}

Retrieved Evidence:
{retrieved_context}

Decide:

1. Is there enough evidence
to answer the question?

Respond ONLY with:

YES

or

NO
"""

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },
        json={
            "model": "openai/gpt-oss-120b:free",
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }
    )

    data = response.json()

    return data["choices"][0]["message"]["content"]
def main():

    question = (
        "How do AI agents use memory?"
    )

    evidence = """
    AI agents can store previous
    interactions and retrieve them
    when needed.
    """

    result = reflection_decision(
        question,
        evidence
    )

    print(result)


if __name__ == "__main__":
    main()