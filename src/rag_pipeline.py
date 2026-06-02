"""
Purpose:
Research Assistant using RAG + Planner + Reflector + Memory

Author:
Shivansh Singh
"""

import json
import os
import requests

from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# --------------------------------------------------
# Memory
# --------------------------------------------------

conversation_history = []


# --------------------------------------------------
# OpenRouter Key
# --------------------------------------------------

def get_openrouter_key():

    load_dotenv(".env")

    return os.getenv("OPENROUTER_API_KEY")


# --------------------------------------------------
# Planner
# --------------------------------------------------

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


# --------------------------------------------------
# Reflector
# --------------------------------------------------

def reflect_answer(question, answer):

    api_key = get_openrouter_key()

    prompt = f"""
You are a research reviewer.

Question:
{question}

Answer:
{answer}

Review the answer.

Check:
1. Is it complete?
2. Is anything missing?
3. Can it be improved?

If the answer is good,
respond ONLY with:

YES

Otherwise provide an improved version.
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


# --------------------------------------------------
# Load Embeddings
# --------------------------------------------------

def load_research_chunks():

    with open(
        "../embeddings/embeddings.json",
        "r"
    ) as file:

        return json.load(file)


# --------------------------------------------------
# Retrieve Chunks
# --------------------------------------------------

def retrieve_relevant_chunks(
    question,
    research_chunks,
    embedding_model,
    top_k=5
):

    question_embedding = embedding_model.encode(
        question
    ).reshape(1, -1)

    similarity_scores = []

    for chunk_data in research_chunks:

        chunk_embedding = [
            chunk_data["embedding"]
        ]

        similarity = cosine_similarity(
            question_embedding,
            chunk_embedding
        )[0][0]

        similarity_scores.append(
            (
                similarity,
                chunk_data
            )
        )

    similarity_scores.sort(
        reverse=True,
        key=lambda item: item[0]
    )

    return similarity_scores[:top_k]


# --------------------------------------------------
# Prompt Builder
# --------------------------------------------------

def create_prompt(
    question,
    retrieved_chunks,
    conversation_history
):

    context = ""

    for rank, (_, chunk_data) in enumerate(
        retrieved_chunks,
        start=1
    ):

        context += (
            f"\nSource {rank}: "
            f"{chunk_data['paper']}\n"
        )

        context += (
            f"{chunk_data['chunk']}\n\n"
        )

    history_text = ""

    for interaction in conversation_history:

        history_text += (
            f"\nPrevious Question: "
            f"{interaction['question']}\n"
        )

        history_text += (
            f"Previous Answer: "
            f"{interaction['answer']}\n"
        )

    prompt = f"""
You are a research assistant.

Conversation History:
{history_text}

Question:
{question}

Research Context:
{context}

Instructions:
1. Answer clearly.
2. Summarize key findings.
3. Mention which sources were used.
4. If information is missing, say so.

Answer the question using the
conversation history and research context.

Answer:
"""

    return prompt


# --------------------------------------------------
# Generate Answer
# --------------------------------------------------

def generate_answer(prompt):

    api_key = get_openrouter_key()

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

    try:

        return data["choices"][0]["message"]["content"]

    except Exception:

        return json.dumps(
            data,
            indent=2
        )


# --------------------------------------------------
# Main
# --------------------------------------------------

def main():

    global conversation_history

    print("\nResearch Assistant Ready\n")

    while True:

        question = input(
            "\nEnter your question (or type exit): "
        )

        if question.lower() == "exit":
            break

        print("\nCreating research plan...\n")

        plan = create_plan(question)

        print("\nLoading embedding model...")

        embedding_model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        print("Loading research chunks...")

        research_chunks = load_research_chunks()

        print("Retrieving relevant papers...")

        retrieved_chunks = retrieve_relevant_chunks(
            question,
            research_chunks,
            embedding_model
        )

        print("Generating answer...\n")

        prompt = create_prompt(
            question,
            retrieved_chunks,
            conversation_history
        )

        answer = generate_answer(
            prompt
        )

        print("Reflecting on answer...\n")

        reflection = reflect_answer(
            question,
            answer
        )

        if reflection.strip() != "YES":

            answer = reflection

        conversation_history.append(
            {
                "question": question,
                "answer": answer
            }
        )

        print("\n" + "=" * 80)

        print("\nRESEARCH PLAN\n")
        print(plan)

        print("\n" + "=" * 80)

        print("\nANSWER\n")
        print(answer)

        print("\n" + "=" * 80)

        print("\nSOURCES USED\n")

        for rank, (score, chunk_data) in enumerate(
            retrieved_chunks,
            start=1
        ):

            print(
                f"{rank}. {chunk_data['paper']} "
                f"(Similarity: {score:.4f})"
            )

        print("\n" + "=" * 80)


if __name__ == "__main__":
    main()