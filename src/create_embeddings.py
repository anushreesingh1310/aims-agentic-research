import os
import json
from sentence_transformers import SentenceTransformer

# Load chunk data
with open("chunks/chunks.json", "r") as f:
    chunks = json.load(f)

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Store embeddings
embedded_chunks = []

# Generate embeddings
for item in chunks:

    chunk_text = item["chunk"]

    embedding = model.encode(chunk_text).tolist()

    embedded_chunks.append({
        "paper": item["paper"],
        "chunk": chunk_text,
        "embedding": embedding
    })

print(f"\nCreated embeddings for {len(embedded_chunks)} chunks!")

# Create embeddings folder
os.makedirs("embeddings", exist_ok=True)

with open("embeddings/embeddings.json", "w") as f:
    json.dump(embedded_chunks, f)

# Save embeddings
with open("../embeddings/embeddings.json", "w") as f:
    json.dump(embedded_chunks, f)