
from core.rag_pipeline import ask_question


def run_test():
    print("\nStarting DocuMind AI Groq test...\n")

    question = (
        "What is DocuMind AI and which vector database does it use?"
    )

    print("Question:", question)
    print("\nGenerating answer...\n")

    result = ask_question(question)

    print("=" * 60)
    print("ANSWER")
    print("=" * 60)

    print(result["answer"])

    print("\n" + "=" * 60)
    print("SOURCES")
    print("=" * 60)

    for source in result["sources"]:
        print("Document:", source["source"])

        if source["page"] is not None:
            print("Page:", source["page"])

    print("\nSUCCESS: Groq integration is working!")


if __name__ == "__main__":
    run_test()
