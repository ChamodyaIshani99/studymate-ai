
from dotenv import load_dotenv

from app.services.document_loader import load_pdf
from app.services.text_splitter import split_documents

from app.rag.vector_store import create_vector_store
from app.rag.rag_pipeline import run_rag_pipeline


# Load environment variables
load_dotenv()


def main():

    print("\n===== STUDYMATE AI =====")

    # Step 1: Load PDF
    print("\nLoading PDF...")

    documents = load_pdf("data/sample.pdf")

    if not documents:
        print("No documents found!")
        return

    # Step 2: Split documents
    print("\nCreating chunks...")

    chunks = split_documents(documents)

    if not chunks:
        print("No chunks found!")
        return

    # Step 3: Create vector store
    print("\nCreating ChromaDB...")

    vector_store = create_vector_store(chunks)

    print("\nStudyMate AI is ready!")

    # Step 4: Question-answer loop
    while True:

        question = input(
            "\nAsk a question (type 'exit' to quit): "
        ).strip()

        if question.lower() == "exit":
            print("Thank you for using StudyMate AI!")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:

            print("\nGenerating answer...")

            # Step 5: Run RAG pipeline
            result = run_rag_pipeline(
                vector_store,
                question,
                k=3
            )

            # Step 6: Display answer
            print("\n===== AI ANSWER =====")

            print(result["answer"])

            # Step 7: Display sources
            print("\n===== SOURCES =====")

            for index, source in enumerate(
                result["sources"]
            ):

                print(f"\nSource {index + 1}")

                print("Page:", source["page"])

                print("Distance:", round(
                    source["distance"], 4
                ))

                print("Content:")
                print(source["content"][:250])

        except Exception as e:

            print("\nError:", str(e))


if __name__ == "__main__":
    main()
