from pypdf import PdfReader

CHUNK_SIZE = 800   # best: Retrieval 13/13, Answers 12/15
# CHUNK_SIZE = 400   # Retrieval 12/13, Answers 10/15
# CHUNK_SIZE = 1200  # Retrieval 13/13, Answers 10/15
OVERLAP = 100


def load_pdf(path):
    reader = PdfReader(path)
    pages = []
    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        pages.append((page_number, text))
    return pages


def chunk_text(text, size=CHUNK_SIZE, overlap=OVERLAP):
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks


def build_chunks(path):
    all_chunks = []
    for page_number, text in load_pdf(path):
        for chunk in chunk_text(text):
            if chunk.strip():
                all_chunks.append({"text": chunk, "page": page_number})
    return all_chunks


if __name__ == "__main__":
    chunks = build_chunks("notes.pdf")
    print("Total chunks:", len(chunks))
    print("First chunk:", chunks[0])