
from langchain_core.documents import Document

from core.text_splitter import split_documents
from core.vector_store import (
    add_documents,
    delete_document,
    get_collection_count,
)
from core.retriever import retrieve_documents


TEST_SOURCE = "documind_test_document.txt"


def run_test():
    print("\nStarting DocuMind AI RAG test...\n")

    sample_text = """
    DocuMind AI is an intelligent document research assistant.

    It uses Retrieval Augmented Generation to answer questions
    using information extracted from uploaded documents.

    The application uses ChromaDB for persistent vector storage
    and Hugging Face for generating text embeddings.

    Groq provides the language model used to generate answers.
    """

    documents = [
        Document(
            page_content=sample_text,
            metadata={
                "source": TEST_SOURCE,
                "file_type": "txt",
            },
        )
    ]

    try:
        # Step 1: Split documents
        print("1. Splitting documents...")

        chunks = split_documents(documents)

        print(f"   Created {len(chunks)} chunks.")

        # Step 2: Store embeddings
        print("\n2. Storing embeddings in ChromaDB...")

        count = add_documents(chunks)

        print(f"   Stored {count} chunks.")

        # Step 3: Check collection
        print("\n3. Checking ChromaDB...")

        total = get_collection_count()

        print(f"   Total stored chunks: {total}")

        # Step 4: Retrieve relevant chunks
        print("\n4. Testing retrieval...")

        results = retrieve_documents(
            "Which vector database does DocuMind AI use?"
        )

        if not results:
            raise RuntimeError("No documents retrieved.")

        for index, result in enumerate(results, start=1):
            print(f"\nResult {index}:")
            print("Source:", result.metadata["source"])
            print("Content:", result.page_content[:250])

        print("\nSUCCESS: RAG core is working!")

    finally:
        # Remove test document
        delete_document(TEST_SOURCE)

        print("\nTest document removed.")


if __name__ == "__main__":
    run_test()
