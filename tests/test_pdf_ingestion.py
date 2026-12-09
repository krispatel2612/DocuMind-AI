
from pathlib import Path

from core.document_loader import load_document
from core.text_splitter import split_documents
from core.vector_store import add_documents, get_collection_count
from core.rag_pipeline import ask_question


PDF_PATH = Path("Artifacts") / "Articles.pdf"


def run_test():
    print("\nStarting DocuMind AI PDF ingestion test...\n")

    # 1. Check that the PDF exists
    if not PDF_PATH.exists():
        raise FileNotFoundError(f"PDF not found: {PDF_PATH}")

    print("1. Loading PDF...")

    # 2. Read and extract PDF content
    file_bytes = PDF_PATH.read_bytes()

    documents = load_document(
        file_name=PDF_PATH.name,
        file_bytes=file_bytes,
    )

    print(f"   Extracted {len(documents)} pages/sections.")

    # 3. Split extracted text
    print("\n2. Splitting PDF into chunks...")

    chunks = split_documents(documents)

    print(f"   Created {len(chunks)} chunks.")

    # 4. Store chunks in ChromaDB
    print("\n3. Storing PDF embeddings in ChromaDB...")

    stored_count = add_documents(
        chunks,
        replace_existing=True,
    )

    print(f"   Stored {stored_count} chunks.")

    # 5. Check database
    print("\n4. Checking ChromaDB...")

    total_count = get_collection_count()

    print(f"   Total stored chunks: {total_count}")

    # 6. Ask a question about the PDF
    print("\n5. Testing question answering with Groq...")

    question = (
        "What is the main subject of this document? "
        "Summarize the important information."
    )

    print("\nQuestion:", question)
    print("\nGenerating answer...\n")

    result = ask_question(
        query=question,
        source=PDF_PATH.name,
    )

    # 7. Display answer
    print("=" * 65)
    print("DOCUMIND AI ANSWER")
    print("=" * 65)

    print(result["answer"])

    # 8. Display source citations
    print("\n" + "=" * 65)
    print("SOURCE REFERENCES")
    print("=" * 65)

    for source in result["sources"]:
        print("Document:", source["source"])

        if source["page"] is not None:
            print("Page:", source["page"])

    print("\nSUCCESS: PDF ingestion and RAG pipeline test completed!")


if __name__ == "__main__":
    run_test()
