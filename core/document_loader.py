
from io import BytesIO
from pathlib import Path

from docx import Document as DocxDocument
from langchain_core.documents import Document
from pypdf import PdfReader


SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt"}


def load_document(file_name: str, file_bytes: bytes) -> list[Document]:
    extension = Path(file_name).suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Unsupported file format: {extension}")

    if not file_bytes:
        raise ValueError(f"{file_name} is empty.")

    documents = []

    if extension == ".pdf":
        reader = PdfReader(BytesIO(file_bytes))

        if reader.is_encrypted:
            raise ValueError(f"{file_name} is password protected.")

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""

            if text.strip():
                documents.append(
                    Document(
                        page_content=text,
                        metadata={
                            "source": file_name,
                            "page": page_number,
                            "file_type": "pdf",
                        },
                    )
                )

    elif extension == ".docx":
        doc = DocxDocument(BytesIO(file_bytes))

        text = "\n".join(
            paragraph.text
            for paragraph in doc.paragraphs
            if paragraph.text.strip()
        )

        if text.strip():
            documents.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": file_name,
                        "file_type": "docx",
                    },
                )
            )

    elif extension == ".txt":
        text = file_bytes.decode("utf-8-sig")

        if text.strip():
            documents.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": file_name,
                        "file_type": "txt",
                    },
                )
            )

    if not documents:
        raise ValueError(
            f"No extractable text found in {file_name}. "
            "Scanned PDFs may require OCR."
        )

    return documents


def get_document_info(documents: list[Document]) -> dict:
    sources = {
        doc.metadata.get("source")
        for doc in documents
    }

    return {
        "total_pages_or_sections": len(documents),
        "total_documents": len(sources),
        "sources": sorted(sources),
        "total_characters": sum(
            len(doc.page_content)
            for doc in documents
        ),
    }
