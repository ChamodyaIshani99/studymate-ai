
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings


# Locate backend/.env
BASE_DIR = Path(__file__).resolve().parents[2]

ENV_PATH = BASE_DIR / ".env"

# Load environment variables
load_dotenv(ENV_PATH)


def get_embedding_model():

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY is missing. "
            "Please check your backend/.env file."
        )

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small",
        api_key=api_key
    )

    return embeddings


def generate_embeddings(text_chunks):

    embeddings = get_embedding_model()

    texts = [
        chunk.page_content
        for chunk in text_chunks
    ]

    vectors = embeddings.embed_documents(texts)

    print(f"Generated {len(vectors)} embeddings")

    if vectors:
        print(f"Vector dimensions: {len(vectors[0])}")

    return vectors
