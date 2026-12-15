def retrieve_documents(retriever, question):

    results = retriever.invoke(question)

    return results


def retrieve_with_scores(vector_store, question, k=3):

    results = vector_store.similarity_search_with_score(
        question,
        k=k
    )

    return results