
import os
import requests
import arxiv


# Create papers folder
os.makedirs("../papers", exist_ok=True)


queries = [

    # Agentic AI
    "LLM agents",
    "AI agents",
    "Autonomous agents",
    "Agentic AI",
    "Agent workflows",

    # RAG
    "Retrieval Augmented Generation",
    "Agentic RAG",
    "Graph RAG",
    "Hybrid RAG",
    "Long context RAG",

    # Planning
    "Planning agents",
    "Task decomposition",
    "Reasoning agents",
    "Hierarchical planning",

    # Reflection
    "Reflexion",
    "Self reflection LLM",
    "Self correction language models",

    # Memory
    "Agent memory",
    "Long term memory agents",
    "Memory augmented agents",
    "Mem0",

    # Tool Use
    "Tool use language models",
    "Function calling LLM",
    "Tool augmented language models",

    # Multi Agent
    "Multi-agent systems",
    "Collaborative agents",
    "Agent communication",

    # Evaluation
    "Agent evaluation",
    "Benchmarking AI agents",

    # Knowledge Graphs
    "Knowledge graph RAG",
    "Graph reasoning LLM",

    # Long Context
    "Long context language models",
    "Context engineering",

    # Research Assistants
    "Research agents",
    "Scientific discovery agents"
]


client = arxiv.Client()


for query in queries:

    print(f"\nSearching: {query}")

    search = arxiv.Search(
        query=query,
        max_results=80,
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