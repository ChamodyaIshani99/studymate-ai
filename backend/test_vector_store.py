from dotenv import load_dotenv

from app.services.document_loader import load_pdf
from app.services.text_splitter import split_documents

from app.rag.vector_store import (
    create_vector_store,
    search_documents
)

load_dotenv()

# Step 1: Load PDF
documents = load_pdf("data/sample.pdf")

# Step 2: Create chunks
chunks = split_documents(documents)

print("Total chunks:", len(chunks))

# Step 3: Store in ChromaDB
vector_store = create_vector_store(chunks)

print("Documents stored successfully!")

# Step 4: Search
question = input("\nAsk a question: ")

results = search_documents(
    vector_store,
    question,
    k=3
)

# Step 5: Display results
print("\nRelevant Documents:")

for index, result in enumerate(results):

    print(f"\nResult {index + 1}")

    print(result.page_content)

    print("Metadata:", result.metadata)