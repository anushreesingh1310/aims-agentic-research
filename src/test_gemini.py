"""
Purpose:
Verify Gemini API connectivity before integrating
it into the research assistant pipeline.

Author: Shivansh Singh
"""

import os

from dotenv import load_dotenv
import google.generativeai as genai


def get_gemini_model():

    load_dotenv(dotenv_path=".env")

    api_key = os.getenv("GEMINI_API_KEY")

    genai.configure(api_key=api_key)

    return genai.GenerativeModel("gemini-2.5-flash")


def main():

    model = get_gemini_model()

    response = model.generate_content(
        "Explain AI agents in 3 concise sentences."
    )

    print("\nGemini Response:\n")
    print(response.text)


if __name__ == "__main__":
    main()