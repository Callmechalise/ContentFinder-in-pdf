import fitz
from pathlib import Path
import json


PDF_FOLDER = Path("pdfs")
OUTPUT_FOLDER = Path("extracted")


def extract_pdf(pdf_path):

    pdf = fitz.open(pdf_path)

    extracted_pages = []

    for page_number, page in enumerate(pdf, start=1):

        text = page.get_text("text")

        extracted_pages.append({
            "filename": pdf_path.name,
            "page_number": page_number,
            "content": text.strip()
        })

    pdf.close()

    return extracted_pages


def extract_all_pdfs():

    OUTPUT_FOLDER.mkdir(exist_ok=True)

    all_documents = []

    pdf_files = list(PDF_FOLDER.glob("*.pdf"))

    if not pdf_files:
        print("No PDF files found!")
        return

    for pdf_path in pdf_files:

        print(f"Extracting: {pdf_path.name}")

        pages = extract_pdf(pdf_path)

        all_documents.extend(pages)

    output_file = OUTPUT_FOLDER / "documents.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(
            all_documents,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nExtraction completed!")
    print(f"Total PDFs: {len(pdf_files)}")
    print(f"Total pages: {len(all_documents)}")
    print(f"Output: {output_file}")


if __name__ == "__main__":
    extract_all_pdfs()
