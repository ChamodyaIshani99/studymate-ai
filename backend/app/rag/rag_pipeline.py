
from app.rag.retrieval import retrieve_with_scores
from app.rag.generation import generate_answer


# Initial experimental threshold
MAX_DISTANCE = 0.75

NO_ANSWER = (
    "I cannot find relevant information "
    "in the uploaded document."
)


def run_rag_pipeline(
    vector_store,
    question,
    k=3
):

    # Step 1: Retrieve documents with scores
    results = retrieve_with_scores(
        vector_store,
        question,
        k=k
    )

    # Step 2: Filter irrelevant documents
    relevant_results = [
        (document, score)
        for document, score in results
        if float(score) <= MAX_DISTANCE
    ]

    print("\n===== RETRIEVAL EVALUATION =====")

    for document, score in results:

        status = (
            "ACCEPTED"
            if float(score) <= MAX_DISTANCE
            else "REJECTED"
        )

        print(
            f"Distance: {float(score):.4f} | {status}"
        )

    # Step 3: Check whether relevant documents exist
    if not relevant_results:

        return {
            "question": question,
            "answer": NO_ANSWER,
            "sources": []
        }

    # Step 4: Extract relevant documents
    documents = [
        document
        for document, score in relevant_results
    ]

    # Step 5: Generate answer using relevant context
    answer = generate_answer(
        question,
        documents
    )

    # Step 6: Prepare source information
    sources = []

    for document, score in relevant_results:

        page = document.metadata.get("page", 0)

        if isinstance(page, int):
            page += 1

        sources.append({
            "page": page,
            "content": document.page_content,
            "distance": float(score),
            "source": document.metadata.get(
                "source", "Unknown"
            )
        })

    # Step 7: Return final response
    return {
        "question": question,
        "answer": answer,
        "sources": sources
    }
