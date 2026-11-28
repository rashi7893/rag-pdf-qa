from dotenv import load_dotenv
from google import genai
from google.genai import types
from rag import build_chunks

load_dotenv()
client = genai.Client()

def embed_texts(texts, task="RETRIEVAL_DOCUMENT"):
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=texts,
        config=types.EmbedContentConfig(task_type=task),
    )
    return [e.values for e in result.embeddings]

if __name__ == "__main__":
    chunks = build_chunks("notes.pdf")
    vecs = embed_texts([c["text"] for c in chunks[:2]])
    print(len(vecs), len(vecs[0]))