import fitz
import os

# Path to papers folder
papers_folder = "../papers"

# Loop through all PDFs
for filename in os.listdir(papers_folder):

    if filename.endswith(".pdf"):

        pdf_path = os.path.join(papers_folder, filename)

        print(f"\nReading: {filename}")

        # Open PDF
        doc = fitz.open(pdf_path)

        full_text = ""

        # Read all pages
        for page in doc:
            full_text += page.get_text()

        # Print first 1000 characters
        print(full_text[:1000])

        print("\n" + "="*50)