# Agentic Research System

## Overview

This project implements an Agentic Research System capable of answering questions from research papers and evaluating response quality against benchmark datasets.

The system combines document retrieval, large language models, and automated evaluation pipelines to assess research-oriented question answering performance.

---

## Features

- Research paper ingestion
- Question-answering pipeline
- Retrieval-augmented generation
- Automated evaluation
- Benchmark comparison

---

## Repository Structure

```text
.
├── papers/
├── questions.json
├── src/
├── evaluation/
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Run evaluation:

```bash
python evaluation.py
```

---

## Dataset

Questions are stored in:

```text
questions.json
```

Research papers are stored in the designated papers directory.

---

## Evaluation

The system evaluates generated answers against benchmark responses using automated metrics.

---

## Future Improvements

- Additional research papers
- Better retrieval methods
- Improved answer generation
- Expanded benchmark datasets

---

## Author

Anushree Singh