import chromadb
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

EMBED_MODEL = "gemini-embedding-001"

db = chromadb.PersistentClient(path="chroma_db")
collection = db.get_collection("notes")


def search(question, k=3):
    result = client.models.embed_content(
        model=EMBED_MODEL,
        contents=[question],
        config=types.EmbedContentConfig(task_type="RETRIEVAL_QUERY"),
    )
    vector = result.embeddings[0].values
    return collection.query(query_embeddings=[vector], n_results=k)


if __name__ == "__main__":
    question = " explain the primary goals of literature review. "
    hits = search(question)
    for text, meta, dist in zip(
        hits["documents"][0], hits["metadatas"][0], hits["distances"][0]
    ):
        print(f"--- page {meta['page']} (distance {dist:.3f}) ---")
        print(text[:300])
        print()