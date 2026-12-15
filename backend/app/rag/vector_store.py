from langchain_chroma import Chroma

from app.rag.embeddings import get_embedding_model


def create_vector_store(chunks):

    embeddings = get_embedding_model()

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name="studymate_documents",
        persist_directory="./chroma_db"
    )

    print("Documents stored in ChromaDB successfully!")

    return vector_store


def create_retriever(vector_store, k=3):

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={
            "k": k
        }
    )

    return retriever


def search_documents(vector_store, query, k=3):

    results = vector_store.similarity_search_with_score(
        query,
        k=k
    )

    return results