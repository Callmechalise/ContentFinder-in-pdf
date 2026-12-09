
import json
from pathlib import Path


INPUT_FILE = Path("extracted/documents.json")
OUTPUT_FILE = Path("extracted/chunks.json")

CHUNK_SIZE = 150
OVERLAP = 30


def create_chunks(text, chunk_size=CHUNK_SIZE, overlap=OVERLAP):

    words = text.split()

    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk_words = words[start:end]

        chunk_text = " ".join(chunk_words)

        chunks.append(chunk_text)

        start += chunk_size - overlap

    return chunks


def process_documents():

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        documents = json.load(file)

    all_chunks = []

    chunk_id = 1

    for document in documents:

        text = document["content"]

        chunks = create_chunks(text)

        for chunk in chunks:

            all_chunks.append({
                "chunk_id": chunk_id,
                "filename": document["filename"],
                "page_number": document["page_number"],
                "content": chunk
            })

            chunk_id += 1

    OUTPUT_FILE.parent.mkdir(exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:

        json.dump(
            all_chunks,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("Chunking completed!")
    print("Total chunks:", len(all_chunks))


process_documents()
