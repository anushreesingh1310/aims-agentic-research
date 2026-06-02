"""
Purpose:
Verify OpenRouter API connectivity.

Author: Shivansh Singh
"""

import os
import requests

from dotenv import load_dotenv


def get_openrouter_key():

    load_dotenv(".env")

    return os.getenv("OPENROUTER_API_KEY")


def ask_model(question):

    api_key = get_openrouter_key()

    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },
        json={
            "model": "openai/gpt-oss-120b:free",
            "messages": [
                {
                    "role": "user",
                    "content": question
                }
            ]
        }
    )

    data = response.json()

    return data["choices"][0]["message"]["content"]


def main():

    result = ask_model(
        "Explain AI agents in 3 concise sentences."
    )

    print(result)


if __name__ == "__main__":
    main()