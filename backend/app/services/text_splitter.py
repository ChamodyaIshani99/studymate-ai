import re

from langchain_text_splitters import RecursiveCharacterTextSplitter


def clean_text(text):

    # Remove URLs
    text = re.sub(
        r'https?://\S+|www\.\S+',
        '',
        text
    )

    # Remove excessive whitespace
    text = re.sub(r'\s+', ' ', text)

    return text.strip()


def split_documents(documents):

    cleaned_documents = []

    for document in documents:

        cleaned_content = clean_text(
            document.page_content
        )

        # Ignore very short or useless content
        if len(cleaned_content) < 40:
            continue

        document.page_content = cleaned_content

        cleaned_documents.append(document)

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = text_splitter.split_documents(
        cleaned_documents
    )

    # Remove chunks containing too little useful text
    chunks = [
        chunk for chunk in chunks
        if len(chunk.page_content.strip()) >= 40
    ]

    print(f"Original pages: {len(documents)}")
    print(f"Clean pages: {len(cleaned_documents)}")
    print(f"Total chunks: {len(chunks)}")

    return chunks