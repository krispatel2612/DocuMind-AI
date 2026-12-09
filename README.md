# 📚 DocuMind AI — Intelligent Multi-Document Research Assistant

**DocuMind AI** is an AI-powered document research assistant that allows users to upload documents, ask questions in natural language, generate summaries, and retrieve relevant information with source references.

Built using **Retrieval-Augmented Generation (RAG)**, LangChain, Hugging Face embeddings, ChromaDB, Groq, and Streamlit, DocuMind AI makes document research faster and more convenient.

---

## ✨ Features

- **Multi-format document upload:** Upload PDF, DOCX, and TXT files.
- **Intelligent document processing:** Extract and split document content into manageable chunks.
- **Semantic search:** Find relevant information using vector embeddings.
- **AI-powered question answering:** Ask questions about uploaded documents using Groq.
- **Document summarization:** Generate AI-powered summaries of selected documents.
- **Source references:** Display document filenames and page references supporting answers.
- **Multi-document support:** Store and search across multiple uploaded documents.
- **Interactive chat interface:** Ask follow-up questions through a Streamlit interface.
- **Persistent vector storage:** Store document embeddings locally using ChromaDB.

## 🛠️ Technology Stack

| Category               | Technology                           |
| ---------------------- | ------------------------------------ |
| Programming Language   | Python                               |
| Frontend               | Streamlit                            |
| LLM Integration        | Groq                                 |
| Language Model         | GPT-OSS 120B (`openai/gpt-oss-120b`) |
| RAG Framework          | LangChain                            |
| Embedding Model        | Sentence Transformers                |
| Embeddings             | Hugging Face                         |
| Vector Database        | ChromaDB                             |
| Document Processing    | PyPDF, python-docx                   |
| Environment Management | python-dotenv                        |

## 🏗️ System Architecture

DocuMind AI follows a Retrieval-Augmented Generation architecture.

```mermaid
flowchart TD
    A[User uploads documents] --> B[Document Loader]
    B --> C[Text Extraction]
    C --> D[Text Splitter]
    D --> E[Hugging Face Embeddings]
    E --> F[(ChromaDB)]
    G[User Question] --> H[Semantic Retrieval]
    F --> H
    H --> I[Relevant Document Chunks]
    I --> J[Groq LLM]
    J --> K[AI Generated Answer]
    K --> L[Source References]
    K --> M[Streamlit Interface]
    L --> M
```

### RAG Workflow

1. Users upload documents through the Streamlit interface.
2. The document loader extracts text from uploaded files.
3. The extracted text is divided into smaller chunks.
4. Hugging Face generates vector embeddings for each chunk.
5. ChromaDB stores the embeddings and associated metadata.
6. When a user asks a question, semantic search retrieves relevant chunks.
7. Retrieved content is passed to the Groq language model.
8. The model generates a document-grounded response.
9. The application displays the answer and available source references.

## 📂 Project Structure

```text
DocuMind-AI/
│
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── config/
│   ├── __init__.py
│   └── settings.py
│
├── core/
│   ├── __init__.py
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   └── rag_pipeline.py
│
├── database/
│   └── __init__.py
│
├── components/
│   └── __init__.py
│
├── utils/
│   └── __init__.py
│
├── tests/
│   ├── __init__.py
│   ├── test_rag_core.py
│   ├── test_groq.py
│   └── test_pdf_ingestion.py
│
├── Artifacts/
│   └── Articles.pdf
│
└── data/
    ├── uploads/
    └── chroma_db/
```

*Note: Local databases, uploaded files, and virtual environments should not be committed to GitHub.*

## ⚙️ Installation and Setup

Follow these steps to run DocuMind AI locally.

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/DocuMind-AI.git
```

Navigate to the project directory:

```bash
cd DocuMind-AI
```

### 2. Create a virtual environment

Python 3.11 is recommended for this project.

```powershell
py -3.11 -m venv .venv
```

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file from the example:

```powershell
Copy-Item .env.example .env
```

Open `.env` and configure your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
LLM_MODEL=openai/gpt-oss-120b
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2

CHROMA_DB_PATH=./data/chroma_db
DATABASE_PATH=./data/documind.db

CHUNK_SIZE=1000
CHUNK_OVERLAP=200
RETRIEVER_K=5
```

Get your Groq API key from:

[https://console.groq.com/keys](https://console.groq.com/keys)

**Security:** Never commit your `.env` file or expose your API key publicly.

### 5. Run the application

```powershell
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 🚀 How to Use

1. Launch DocuMind AI.
2. Upload one or more PDF, DOCX, or TXT documents.
3. Click **Process Documents**.
4. Select a document or choose all documents.
5. Ask questions about the uploaded content.
6. View AI-generated answers and their source references.
7. Use the summarization feature to summarize a selected document.

## 🧪 Testing

The project includes tests for its main RAG components.

Run the core RAG test:

```powershell
python -m tests.test_rag_core
```

Test Groq integration:

```powershell
python -m tests.test_groq
```

Test PDF ingestion and question answering:

```powershell
python -m tests.test_pdf_ingestion
```

## 🔮 Future Enhancements

Planned improvements include:

- Persistent chat history using SQLite.
- User authentication and individual workspaces.
- Document comparison and cross-document reasoning.
- Improved source highlighting and citation accuracy.
- Export summaries and answers to PDF and DOCX.
- Advanced retrieval and RAG evaluation.
- Cloud deployment.

## 🔐 Security

- Store API keys in environment variables.
- Exclude `.env` and local secrets from version control.
- Avoid committing uploaded documents or local vector databases.
- Validate uploaded file types and handle document-processing errors.

## 📸 Application Screenshots

Add your application screenshot to:

```text
docs/screenshots/dashboard.png
```

Then display it here:



## 📜 License and Attribution

This project is an enhanced derivative of the original:

**Question-Answering-System-using-RAG**

## 👨‍💻 Author

**Kris Patel**

GitHub: [https://github.com/krispatel2612](https://github.com/krispatel2612)

---

⭐ If you find DocuMind AI interesting, consider giving the repository a star!

**DocuMind AI — Making document research smarter with AI.**
