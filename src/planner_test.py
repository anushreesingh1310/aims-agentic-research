import os
import json
import requests

from dotenv import load_dotenv


def get_openrouter_key():

    load_dotenv(".env")

    return os.getenv("OPENROUTER_API_KEY")


def create_plan(question):

    api_key = get_openrouter_key()

    prompt = f"""
You are a research planner.

Break the question into 3-5 smaller
research questions.

Question:
{question}

Return only a numbered list.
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

    question = input(
        "Enter a research question: "
    )

    plan = create_plan(
        question
    )

    print("\nPLAN\n")
    print(plan)


if __name__ == "__main__":
    main()