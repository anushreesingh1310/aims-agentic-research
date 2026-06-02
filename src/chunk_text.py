import fitz
import os
import json

# Folder containing PDFs
papers_folder = "../papers"

# Store all chunks
all_chunks = []

# Chunk settings
chunk_size = 500
overlap = 100

# Loop through PDFs
for filename in os.listdir(papers_folder):

    if filename.endswith(".pdf"):

        pdf_path = os.path.join(papers_folder, filename)

        print(f"Processing: {filename}")

        # Open PDF
        doc = fitz.open(pdf_path)

        full_text = ""

        # Extract text
        for page in doc:
            full_text += page.get_text()

        # Split into words
        words = full_text.split()

        # Create chunks
        start = 0

        while start < len(words):

            end = start + chunk_size

            chunk_words = words[start:end]

            chunk_text = " ".join(chunk_words)

            all_chunks.append({
                "paper": filename,
                "chunk": chunk_text
            })

            # Move forward with overlap
            start += chunk_size - overlap

# Create chunks folder
os.makedirs("chunks", exist_ok=True)

with open("chunks/chunks.json", "w") as f:
    json.dump(all_chunks, f, indent=2)


print(f"\nCreated {len(all_chunks)} chunks!")