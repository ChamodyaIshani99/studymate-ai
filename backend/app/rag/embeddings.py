from langchain_openai import OpenAIEmbeddings


def get_embedding_model():

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small"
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