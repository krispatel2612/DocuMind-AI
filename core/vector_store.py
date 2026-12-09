
import uuid

from langchain_core.documents import Document
from langchain_chroma import Chroma

from core.embeddings import get_embeddings
from config.settings import CHROMA_DB_PATH


COLLECTION_NAME = "documind_documents"


def get_vector_store() -> Chroma:
    """
    Connect to the persistent ChromaDB collection.
    """

    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=str(CHROMA_DB_PATH),
    )


def add_documents(
    chunks: list[Document],
    replace_existing: bool = True,
) -> int:
    """
    Add document chunks to ChromaDB.

    Existing chunks from the same source are deleted first
    when replace_existing is enabled.
    """

    if not chunks:
        raise ValueError("No document chunks to store.")

    vector_store = get_vector_store()

    grouped_sources = {}

    for chunk in chunks:
        source = chunk.metadata.get("source")

        if not source:
            raise ValueError(
                "Every chunk must have source metadata."
            )

        grouped_sources.setdefault(source, []).append(chunk)

    if replace_existing:
        for source in grouped_sources:
            vector_store.delete(
                where={"source": source}
            )

    ids = []

    for chunk in chunks:
        source = chunk.metadata["source"]
        page = chunk.metadata.get("page")
        chunk_index = chunk.metadata.get("chunk_index", 0)

        unique_key = (
            f"{source}|{page}|{chunk_index}|"
            f"{chunk.page_content}"
        )

        chunk_id = str(
            uuid.uuid5(uuid.NAMESPACE_URL, unique_key)
        )

        ids.append(chunk_id)

    vector_store.add_documents(
        documents=chunks,
        ids=ids,
    )

    return len(chunks)


def delete_document(source: str) -> None:
    """Delete all chunks belonging to one source document."""

    vector_store = get_vector_store()

    vector_store.delete(
        where={"source": source}
    )


def get_collection_count() -> int:
    """Return the number of stored vector chunks."""

    vector_store = get_vector_store()

    return vector_store._collection.count()


def list_stored_documents() -> list[str]:
    """Return the unique source names in ChromaDB."""

    vector_store = get_vector_store()

    result = vector_store.get(
        include=["metadatas"]
    )

    sources = {
        metadata.get("source")
        for metadata in result.get("metadatas", [])
        if metadata and metadata.get("source")
    }

    return sorted(sources)
