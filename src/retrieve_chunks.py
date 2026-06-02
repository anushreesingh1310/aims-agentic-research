import json
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load embeddings data
with open("../embeddings/embeddings.json", "r") as f:
    embedded_chunks = json.load(f)

# User query
query = input("Enter your question: ")

# Convert query to embedding
query_embedding = model.encode(query).reshape(1, -1)

# Store similarity scores
scores = []

# Compare query with all chunks
for item in embedded_chunks:

    chunk_embedding = [item["embedding"]]

    similarity = cosine_similarity(
        query_embedding,
        chunk_embedding
    )[0][0]

    scores.append((similarity, item))

# Sort by highest similarity
scores.sort(reverse=True, key=lambda x: x[0])

# Print top 3 chunks
print("\nTop Relevant Chunks:\n")

for score, item in scores[:3]:

    print(f"Similarity Score: {score:.4f}")
    print(f"Paper: {item['paper']}")
    print(f"Chunk:\n{item['chunk'][:500]}")
    print("\n" + "="*80 + "\n")