# Resume RAG

This project is a Retrieval-Augmented Generation (RAG) application for study and reference materials. Users can upload documents, the app stores them in the local `data/` folder, the documents are loaded and chunked by the existing ingestion pipeline, embeddings are generated, the vectors are stored in FAISS, and questions are answered using the existing retrieval and summarization flow.

## What the project does

- Loads documents from the local `data/` directory.
- Splits loaded documents into chunks with the current chunking logic.
- Generates embeddings with `all-MiniLM-L6-v2`.
- Stores embeddings and chunk metadata in FAISS.
- Retrieves the most relevant chunks for a user query.
- Uses Groq to summarize the retrieved context.
- Provides a Streamlit upload UI for adding new files without redesigning the ingestion pipeline.

## Project structure

```text
app.py                  # Console/demo entry point
streamlit_app.py        # Upload UI and question answering UI
src/
	data_loader.py        # Loads supported files from data/
	embedding.py          # Chunking and embedding pipeline
	vectorstore.py        # FAISS storage and retrieval
	search.py             # RAG search + Groq summarization
data/                   # Uploaded and local source documents
faiss_store/            # Persisted FAISS index and metadata
```

## Supported document types

The current loader supports:

- PDF
- DOCX
- TXT
- CSV
- XLSX
- JSON

The Streamlit upload UI accepts PDF, DOC, and DOCX files, but the current loader only parses DOCX for Word documents. If you upload a legacy `.doc` file, it will be saved into `data/`, but it will not be ingested unless DOC parsing is added later.

## How the pipeline works

```text
Upload file
	-> save into data/
	-> load_all_documents("data")
	-> chunk documents
	-> generate embeddings
	-> store vectors in FAISS
	-> retrieve relevant chunks
	-> summarize with Groq
```

The raw uploaded files stay in `data/`. The vector store does not store the original file; it stores the embedded chunks and their metadata.

## Requirements

- Python 3.13+
- A virtual environment is recommended
- Internet access for the embedding model download on first run
- A valid `GROQ_API_KEY` in `.env` for question answering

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

## Run the Streamlit upload app

This is the main user-facing flow for uploading documents and asking questions.

```powershell
.\.venv\Scripts\python.exe -m streamlit run streamlit_app.py
```

In the UI:

1. Upload one or more files.
2. Click **Save and ingest**.
3. The files are saved into `data/`.
4. The existing ingestion flow rebuilds the FAISS store.
5. Use the question box to ask about the uploaded content.

## Environment variables

- `GROQ_API_KEY`: Required for the summarization step.
- `GROQ_MODEL`: Optional. Defaults to `llama-3.1-8b-instant`.

## Notes

- The retrieval and ingestion pipeline is intentionally reused as-is.
- Uploaded documents are processed through the same `load_all_documents("data")` flow used by the rest of the project.
- The FAISS store contains chunk embeddings and metadata, not the raw source files.
- The project currently keeps the user interface simple on purpose and avoids a separate ingestion backend.

## Troubleshooting

### `GROQ_API_KEY` error

If the app says the Groq API key is missing, make sure `.env` contains a valid `GROQ_API_KEY` and that Streamlit is being launched from the project environment.

### Missing FAISS index

If `faiss_store/faiss.index` is missing, run `app.py` once or use the upload app to rebuild the index from the files in `data/`.

### Upload works, but query fails

This usually means the document was saved into `data/`, but the index has not been rebuilt yet. Use **Save and ingest** in the Streamlit app.

## Example workflow

1. Place source documents in `data/` or upload them in the Streamlit app.
2. Rebuild the FAISS store.
3. Ask a question.
4. The app retrieves relevant chunks and summarizes them.

## Why this structure

The goal of the project is to keep the RAG pipeline stable and easy to reason about. Instead of introducing a new ingestion system, the upload UI simply acts as a front end to the existing document loader, chunking, embedding, and FAISS search code.
