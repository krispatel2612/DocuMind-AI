
from langchain_core.documents import Document

from core.vector_store import get_vector_store
from config.settings import RETRIEVER_K


def retrieve_documents(
    query: str,
    k: int | None = None,
    source: str | None = None,
) -> list[Document]:
    """
    Retrieve relevant document chunks.

    Args:
        query: User's question.
        k: Number of results to retrieve.
        source: Optional document filter.
    """

    if not query or not query.strip():
        raise ValueError("Search query cannot be empty.")

    vector_store = get_vector_store()

    search_filter = None

    if source:
        search_filter = {
            "source": source
        }

    results = vector_store.similarity_search(
        query=query,
        k=k or RETRIEVER_K,
        filter=search_filter,
    )

    return results


def retrieve_with_scores(
    query: str,
    k: int | None = None,
) -> list[tuple[Document, float]]:
    """
    Retrieve matching documents with similarity distances.

    Lower distance generally means a closer match.
    """

    if not query or not query.strip():
        raise ValueError("Search query cannot be empty.")

    vector_store = get_vector_store()

    return vector_store.similarity_search_with_score(
        query=query,
        k=k or RETRIEVER_K,
    )
