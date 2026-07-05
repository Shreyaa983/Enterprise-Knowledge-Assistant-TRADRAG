from src.data_loader import load_all_documents
from src.vectorstore import FaissVectorStore
from pathlib import Path

# Example usage
if __name__ == "__main__":
    
    docs = load_all_documents("data")
    store = FaissVectorStore("faiss_store")
    faiss_path = Path("faiss_store") / "faiss.index"
    metadata_path = Path("faiss_store") / "metadata.pkl"
    if faiss_path.exists() and metadata_path.exists():
        store.load()
    else:
        store.build_from_documents(docs)
    query = "What is attention mechanism?"
    print(store.query(query, top_k=3))
