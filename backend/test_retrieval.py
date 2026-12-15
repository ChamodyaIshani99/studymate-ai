import os
import shutil

from dotenv import load_dotenv

from app.services.document_loader import load_pdf
from app.services.text_splitter import split_documents

from app.rag.vector_store import create_vector_store
from app.rag.retrieval import retrieve_with_scores


# Load environment variables
load_dotenv()


def main():

    print("\n===== STUDYMATE AI =====")

    # Step 1: Load PDF
    print("\n[1] Loading PDF...")

    documents = load_pdf("data/sample.pdf")

    if not documents:
        print("No text found in PDF!")
        return

    # Step 2: Create chunks
    print("\n[2] Creating text chunks...")

    chunks = split_documents(documents)

    if not chunks:
        print("No useful text chunks found!")
        return

    # Display chunks
    print("\n===== EXTRACTED CHUNKS =====")

    for i, chunk in enumerate(chunks):

        print(f"\nChunk {i + 1}")
        print(chunk.page_content[:300])
        print("Metadata:", chunk.metadata)

    # Step 3: Clear old test database
    print("\n[3] Preparing ChromaDB...")

    if os.path.exists("./chroma_db"):
        shutil.rmtree("./chroma_db")

    # Step 4: Create vector store
    print("\n[4] Generating embeddings and storing vectors...")

    vector_store = create_vector_store(chunks)

    # Step 5: Ask question
    print("\n[5] Ask a question")

    question = input("\nYour question: ").strip()

    if not question:
        print("Please enter a question!")
        return

    # Step 6: Retrieve relevant documents
    print("\n[6] Retrieving relevant documents...")

    results = retrieve_with_scores(
        vector_store,
        question,
        k=3
    )

    # Step 7: Display results
    print("\n===== RETRIEVED RESULTS =====")

    if not results:
        print("No relevant documents found!")
        return

    for index, (document, score) in enumerate(results):

        page = document.metadata.get("page", "Unknown")

        print(f"\nResult {index + 1}")

        print(f"Page: {int(page) + 1 if isinstance(page, int) else page}")

        print(f"Distance Score: {score:.4f}")

        print("\nContent:")
        print(document.page_content)

        print("\nMetadata:")
        print(document.metadata)

    print("\n===== RETRIEVAL COMPLETED =====")


if __name__ == "__main__":
    main()