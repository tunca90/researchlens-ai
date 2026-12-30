import pymupdf
import json

pdf_path = "data/papers/sample.pdf"

pages = []

with pymupdf.open(pdf_path) as document:
    for page_number, page in enumerate(document, start=1):
        text = page.get_text()

        pages.append({
            "page_number": page_number,
            "character_count": len(text),
            "text": text
        })

result = {
    "source": "sample.pdf",
    "total_pages": len(pages),
    "pages": pages
}

with open("data/processed/sample.json", "w", encoding="utf-8") as file:
    json.dump(result, file, indent=2, ensure_ascii=False)

print("Total pages:", len(pages))
print("JSON file successfully saved.")