
from pathlib import Path
import chromadb

from langchain_chroma import Chroma
from app.rag.embeddings import get_embedding_model


BASE_DIR = Path(__file__).resolve().parents[2]

CHROMA_DIR = BASE_DIR / "chroma_db"

COLLECTION_NAME = "studymate_documents"


def create_vector_store(chunks):

    embeddings = get_embedding_model()

    # Connect to persistent ChromaDB
    client = chromadb.PersistentClient(
        path=str(CHROMA_DIR)
    )

    # Check existing collections
    existing_collections = client.list_collections()

    collection_names = [
        collection.name if hasattr(collection, "name")
        else collection
        for collection in existing_collections
    ]

    # Delete old collection using ChromaDB API
    if COLLECTION_NAME in collection_names:

        client.delete_collection(
            name=COLLECTION_NAME
        )

        print("Previous collection deleted.")

    # Create new collection
    vector_store = Chroma(
        client=client,
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings
    )

    # Store new documents
    vector_store.add_documents(chunks)

    print("Documents stored successfully!")

    return vector_store


def load_vector_store():

    if not CHROMA_DIR.exists():
        raise FileNotFoundError(
            "No document database found. Please upload a PDF first."
        )

    embeddings = get_embedding_model()

    client = chromadb.PersistentClient(
        path=str(CHROMA_DIR)
    )

    vector_store = Chroma(
        client=client,
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings
    )

    if vector_store._collection.count() == 0:
        raise ValueError("The document database is empty.")

    return vector_store


def create_retriever(vector_store, k=3):

    return vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": k}
    )


def search_documents(vector_store, query, k=3):

    return vector_store.similarity_search_with_score(
        query,
        k=k
    )
