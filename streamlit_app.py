import streamlit as st


def main() -> None:
    st.set_page_config(page_title="NovaTech Knowledge Assistant", page_icon="📘", layout="wide")
    st.title("NovaTech Solutions Enterprise Knowledge Assistant")
    st.write(
        "Ask questions about NovaTech Solutions internal documentation such as policies, engineering standards, "
        "security practices, and incident response guidance."
    )

    st.subheader("Ask a question")
    query = st.text_input(
        "Question",
        placeholder="For example: What is NovaTech's remote work policy?",
    )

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
