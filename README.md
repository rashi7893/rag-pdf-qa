# RAG PDF Q&A

Ask questions about a 24-page PDF and get answers with page citations.
Built with Python, Gemini API and ChromaDB.

## How it works
PDF -> chunks -> embeddings (gemini-embedding-001) -> ChromaDB -> top matches -> Gemini answers with page numbers.

## Setup
1. Create a venv and install: google-genai, chromadb, pypdf, python-dotenv, pydantic
2. Create a `.env` file with `GEMINI_API_KEY=your_key`
3. Run `python store.py` to build the database
4. Run `python answer.py` to ask questions
5. Run `python run_eval.py` to run the evaluation

## Evaluation
I wrote 15 test questions. Each one checks:
- Retrieval: did search find the right page? (13 questions have a known page)
- Answer: does the answer contain the expected keywords?

## Chunk-size experiment

| Chunk size | Retrieval | Answers |
|---|---|---|
| 400 | 12/13 | 10/15 |
| **800** | **13/13** | **12/15** |
| 1200 | 13/13 | 10/15 |

800 worked best. Smaller chunks lost context, and bigger chunks added noise.

## What I learned
- Retrieval was strong, so most answer failures were from my strict keyword check (for example "imagination" vs "imaginative"). I loosened some keywords to word stems.
- Free-tier models can return 503 errors, so the eval retries failed calls.
- Without an eval, I could not have compared chunk sizes fairly.

## Limitations
- The keyword check is simple and can mark good answers as wrong.
- Only one PDF has been tested.
