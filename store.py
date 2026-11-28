import chromadb
from dotenv import load_dotenv
from google import genai
from google.genai import types

from rag import build_chunks

load_dotenv()
client = genai.Client()

EMBED_MODEL = "gemini-embedding-001"


def embed(texts, task):
    result = client.models.embed_content(
        model=EMBED_MODEL,
        contents=texts,
        config=types.EmbedContentConfig(task_type=task),
    )
    return [e.values for e in result.embeddings]


chunks = build_chunks("notes.pdf")
texts = [c["text"] for c in chunks]
vectors = embed(texts, "RETRIEVAL_DOCUMENT")

db = chromadb.PersistentClient(path="chroma_db")
try:
    db.delete_collection("notes")
except Exception:
    pass
collection = db.create_collection("notes", metadata={"hnsw:space": "cosine"})

collection.add(
    ids=[f"chunk_{i}" for i in range(len(chunks))],
    documents=texts,
    embeddings=vectors,
    metadatas=[{"page": c["page"]} for c in chunks],
)

print("Stored chunks:", collection.count())