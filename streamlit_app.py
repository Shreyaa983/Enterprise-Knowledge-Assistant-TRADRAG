from pathlib import Path

import streamlit as st

from src.data_loader import load_all_documents

DATA_DIR = Path("data")
FAISS_DIR = Path("faiss_store")


def _safe_filename(target_dir: Path, original_name: str) -> Path:
    candidate = target_dir / Path(original_name).name
    if not candidate.exists():
        return candidate

    stem = candidate.stem
    suffix = candidate.suffix
    counter = 1
    while True:
        renamed = target_dir / f"{stem}_{counter}{suffix}"
        if not renamed.exists():
            return renamed
        counter += 1


def _save_uploaded_files(uploaded_files) -> list[Path]:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    saved_files: list[Path] = []
    for uploaded_file in uploaded_files:
        target_path = _safe_filename(DATA_DIR, uploaded_file.name)
        target_path.write_bytes(uploaded_file.getbuffer())
        saved_files.append(target_path)
    return saved_files


def _ingest_uploaded_documents() -> int:
    from src.vectorstore import FaissVectorStore

    documents = load_all_documents(str(DATA_DIR))
    if not documents:
        return 0

    vector_store = FaissVectorStore(str(FAISS_DIR))
    vector_store.build_from_documents(documents)
    return len(documents)


def main() -> None:
    st.set_page_config(page_title="Resume RAG Upload", page_icon="📄", layout="wide")
    st.title("RAG Document Upload")
    st.write("Upload PDF, DOCX, or DOC files. The documents are saved into `data/` and re-ingested with the existing pipeline.")

    uploaded_files = st.file_uploader(
        "Choose files",
        type=["pdf", "doc", "docx"],
        accept_multiple_files=True,
    )

    if st.button("Save and ingest", type="primary", disabled=not uploaded_files):
        saved_files = _save_uploaded_files(uploaded_files)
        try:
            total_documents = _ingest_uploaded_documents()
        except Exception as exc:
            st.error(f"Ingestion failed: {exc}")
        else:
            st.success(f"Saved {len(saved_files)} file(s) and ingested {total_documents} document chunk(s).")
            st.caption("The existing FAISS store was rebuilt using the current loader, chunking, and embedding pipeline.")

    st.divider()
    st.subheader("Ask a question")
    query = st.text_input("Question", placeholder="What is the main topic of the uploaded material?")

    if st.button("Answer", disabled=not query.strip()):
        try:
            from src.search import RAGSearch

            rag_search = RAGSearch()
            answer = rag_search.search_and_summarize(query, top_k=3)
        except Exception as exc:
            st.error(f"Question answering failed: {exc}")
        else:
            st.write(answer)


if __name__ == "__main__":
    main()
