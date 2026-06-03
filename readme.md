# Agentic Research Assistant
This is my attempt on making a agentic deep-research system over a corpus of recent LLM-agent papers, then
measure how much each architectural component actually contributes to answer quality. Currently I have done this with ~200 papers because my device currently doesn't have the computational power of handling more than this. In the near future i would add more papers and update it accordingly.

## Overview

This project implements a research assistant that can answer questions using information retrieved from a collection of AI research papers. The system combines Retrieval-Augmented Generation (RAG) with agentic components such as planning and reflection to improve answer quality.

The motivation behind the project was to explore whether adding simple agentic workflows on top of a standard RAG pipeline can lead to better research-oriented responses.

## Features

* Automated collection of research papers from arXiv
* PDF text extraction
* Document chunking
* Semantic retrieval using embeddings
* Question planning before retrieval
* Reflection-based answer improvement
* Comparison against baseline systems
* Automated evaluation pipeline

## Project Structure

```text
src/
├── download_papers.py
├── extract_text.py
├── chunk_text.py
├── create_embeddings.py
├── baseline.py
├── no_planner.py
├── no_reflector.py
└── rag_pipeline.py

eval/
├── questions.jsonl
├── run_eval.py
└── predictions/

papers/
chunks/
embeddings/
```

## Pipeline

1. Research papers are downloaded from arXiv.
2. PDFs are converted into text.
3. Text is divided into smaller chunks.
4. Embeddings are generated using Sentence Transformers.
5. Relevant chunks are retrieved for a user query.
6. A planner creates a research plan.
7. The LLM generates an answer using retrieved evidence.
8. A reflector reviews the answer before returning it.

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the full agent:

```bash
python src/rag_pipeline.py
```

Run the baseline:

```bash
python src/baseline.py
```

Run evaluation:

```bash
python eval/run_eval.py
```

## Evaluation

The system is evaluated using four configurations:

* Baseline
* No Planner
* No Reflector
* Full Agent

From what i have understood among all evaluated systems, the Full Agent generated the most detailed and comprehensive responses, demonstrating the value of combining structured planning with answer refinement.


## Future Improvements

* Larger paper corpus
* Hybrid retrieval
* Reranking models
* Persistent memory
* Faster vector search

## Author

Anushree Singh
