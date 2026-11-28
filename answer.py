from dotenv import load_dotenv
from google import genai
from google.genai import types

from search import search

load_dotenv()
client = genai.Client()

MODEL = "gemini-3.5-flash-lite"


def answer(question, k=5):
    hits = search(question, k)
    context = ""
    for text, meta in zip(hits["documents"][0], hits["metadatas"][0]):
        context += f"[Page {meta['page']}]\n{text}\n\n"

    prompt =prompt = (
        "Answer the question using ONLY the notes below. "
        "Give a complete answer that covers every relevant point in the notes, "
        "as a short numbered list. "
        "If the notes do not contain the answer, say you could not find it in the notes. "
        "After each point, mention the page number like (page 2).\n\n"
        f"NOTES:\n{context}\n"
        f"QUESTION: {question}"
    )
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(temperature=0.2),
    )
    return response.text


if __name__ == "__main__":
    question = "Explain the primary goals of literature review"
    print(answer(question))