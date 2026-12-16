
from langchain_community.document_loaders import PyPDFLoader


def load_pdf(file_path):

    try:

        loader = PyPDFLoader(file_path)

        documents = loader.load()

        # Remove empty pages
        documents = [
            doc for doc in documents
            if doc.page_content.strip()
        ]

        print("PDF loaded successfully!")
        print(f"Total pages: {len(documents)}")

        return documents

    except Exception as e:

        raise Exception(
            f"PDF loading failed: {str(e)}"
        )
