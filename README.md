# Enterprise Knowledge Assistant

Enterprise Knowledge Assistant is a Retrieval-Augmented Generation (RAG) backend for internal company knowledge access. The demo is framed as a pre-indexed knowledge base for NovaTech Solutions, where employees can ask questions about policies, engineering guidance, operational runbooks, and security practices without changing the underlying retrieval stack.

The current demo ships with a pre-built FAISS index generated from the enterprise knowledge base. The pipeline is intentionally stable and remains exactly the same under the hood: documents are loaded from the local `data/` folder, chunked, embedded, stored in FAISS, retrieved semantically, and summarized by a Groq-hosted Llama model.

## Problem Statement

Large organizations accumulate critical knowledge across handbooks, policies, technical guides, and incident playbooks. This information is useful only if employees can retrieve it quickly and consistently. Enterprise Knowledge Assistant solves that search problem by turning static internal documentation into a semantic question-answering system.

Instead of manually browsing folders or relying on brittle keyword search, employees can ask natural-language questions and receive answers grounded in the indexed enterprise corpus.

## What the system does

- Loads enterprise documents from the local `data/` directory.
- Splits source documents into chunks with `RecursiveCharacterTextSplitter`.
- Generates embeddings with `all-MiniLM-L6-v2`.
- Stores vectors and chunk metadata in FAISS.
- Performs semantic search over the indexed enterprise corpus.
- Sends retrieved context to a Groq-hosted Llama model for answer generation.

## Target knowledge base

The demo is presented as a pre-indexed internal company knowledge base for NovaTech Solutions. Example content areas include:

- Employee Handbook
- Leave Policy
- Remote Work Policy
- Engineering Standards
- API Development Guide
- Security Best Practices
- Incident Response Guide

## Overall Architecture

```text
Local enterprise documents
	-> load_all_documents("data")
	-> chunk documents
	-> generate embeddings
	-> store vectors in FAISS
	-> semantic retrieval for user query
	-> retrieve top-k context
	-> Groq Llama answer generation
```

The raw source documents live in `data/`, while FAISS stores the chunk embeddings and metadata required for retrieval.

## Ingestion Pipeline

The ingestion layer is intentionally simple and reusable:

1. Document files are read from `data/`.
2. Supported file types are converted into LangChain `Document` objects.
3. The documents are split into chunks using the existing recursive text splitter.
4. Chunks are embedded with `all-MiniLM-L6-v2`.
5. Embeddings and metadata are persisted in FAISS.

This design keeps ingestion deterministic and easy to reason about for an internal knowledge base.

## Retrieval Pipeline

When an employee asks a question:

1. The question is encoded into an embedding.
2. FAISS returns the most similar chunks.
3. The retrieved chunk text is assembled into context.
4. The context is passed to the Groq-hosted Llama model.
5. The model produces a grounded answer based on the indexed knowledge base.

## Why RAG is used

RAG is a strong fit for enterprise knowledge because it combines semantic retrieval with generative answers. The model does not need to memorize company policy or internal process documents. Instead, it searches the indexed corpus at query time and answers from the most relevant source material.

This gives the system:

- Better grounding in internal documentation.
- Easier updates when source documents change.
- Lower risk than asking a model to answer from memory alone.
- A clear path to scale across more internal content.

## Current Technologies

- Python 3.13+
- LangChain
- `langchain-community`
- `langchain-text-splitters`
- Sentence Transformers
- FAISS
- Groq
- Streamlit for the lightweight demo interface

## Supported document types

The current loader supports:

- PDF
- DOCX
- TXT
- CSV
- XLSX
- JSON

## Example questions

- What is NovaTech’s remote work policy?
- How many days of leave are available per year?
- What are the API versioning rules?
- What should I do during a production incident?
- Which security practices are mandatory for engineers?
- Where are the engineering review standards documented?

## Project Structure

```text
app.py                  # Console/demo entry point
streamlit_app.py        # Lightweight demo UI for asking questions
src/
	data_loader.py        # Loads supported files from data/
	embedding.py          # Chunking and embedding pipeline
	vectorstore.py        # FAISS storage and retrieval
	search.py             # RAG search + Groq summarization
data/                   # Enterprise knowledge base documents
faiss_store/            # Pre-built FAISS index and metadata
```

## Requirements

- Python 3.13+
- A virtual environment is recommended
- Internet access for the embedding model download on first run
- A valid `GROQ_API_KEY` in `.env` for answer generation

## Setup

1. Create and activate the virtual environment.

```powershell
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies.

```powershell
pip install -r requirement.txt
```

3. Add your Groq key to `.env`.

```env
GROQ_API_KEY=your_key_here
GROQ_MODEL=llama-3.1-8b-instant
```

## Run the console demo

The console app loads the corpus, ensures the FAISS index exists, and prints a retrieval result for a sample query.

```powershell
.\.venv\Scripts\python.exe app.py
```

If the FAISS index is missing, the app will build it from the documents in `data/` first.

## Run the Streamlit demo

This is the lightweight question-answering interface for the pre-indexed enterprise corpus.

```powershell
.\.venv\Scripts\python.exe -m streamlit run streamlit_app.py
```

## Environment variables

- `GROQ_API_KEY`: Required for the summarization step.
- `GROQ_MODEL`: Optional. Defaults to `llama-3.1-8b-instant`.

## Notes

- The underlying ingestion and retrieval pipeline is intentionally unchanged.
- The demo is positioned as a pre-indexed internal knowledge base, not a runtime upload system.
- The FAISS store contains chunk embeddings and metadata, not the raw source files.
- The project keeps the architecture simple so it can remain predictable for enterprise knowledge lookup.

## Troubleshooting

### `GROQ_API_KEY` error

If the app says the Groq API key is missing, make sure `.env` contains a valid `GROQ_API_KEY` and that the app is being launched from the project environment.

### Missing FAISS index

If `faiss_store/faiss.index` is missing, run `app.py` once to rebuild the index from the files in `data/`.

### No answer returned

This usually means the query did not match relevant chunks in the enterprise corpus. Try asking a more specific question about a policy, guide, or operational document.

## Future improvements

- Expand the enterprise corpus with richer internal documentation.
- Add source citation output for each answer.
- Add role-based access control for sensitive knowledge areas.
- Add incremental reindexing when content changes.
- Add evaluation tooling for answer quality and retrieval precision.
- Add stronger metadata filtering by department, document type, or policy category.

## Why this structure

The goal of the project is to keep the RAG pipeline stable and easy to reason about while presenting it as an internal enterprise knowledge assistant. The repository focuses on document ingestion, chunking, embeddings, vector search, and grounded answer generation rather than a separate knowledge management system.
