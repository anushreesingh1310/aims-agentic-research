"""
Purpose:
Download AI Agent research papers from arXiv

Author: Shivansh Singh
"""

import os
import requests
import arxiv


# Create papers folder
os.makedirs("../papers", exist_ok=True)


queries = [
    "LLM agents",
    "Agentic RAG",
    "AI agents",
    "ReAct",
    "Reflexion",
    "Tool use language models",
    "Autonomous agents",
    "Multi-agent systems",
    "Reasoning agents",
    "Planning agents"
]


client = arxiv.Client()


for query in queries:

    print(f"\nSearching: {query}")

    search = arxiv.Search(
        query=query,
        max_results=40,
        sort_by=arxiv.SortCriterion.SubmittedDate
    )

    for result in client.results(search):

        try:

            pdf_url = result.pdf_url

            response = requests.get(pdf_url)

            filename = result.get_short_id() + ".pdf"

            filepath = os.path.join(
                "../papers",
                filename
            )

            # Skip duplicates
            if os.path.exists(filepath):
                continue

            with open(filepath, "wb") as file:
                file.write(response.content)

            print(f"Downloaded: {filename}")

        except Exception as error:

            print(f"Failed: {result.title}")
            print(error)


print("\nDownload complete!")