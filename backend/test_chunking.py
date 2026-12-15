from app.services.document_loader import load_pdf
from app.services.text_splitter import split_documents

# Load PDF
documents = load_pdf("data/sample.pdf")

# Split documents
chunks = split_documents(documents)

print("Total Documents:", len(documents))
print("Total Chunks:", len(chunks))

for index, chunk in enumerate(chunks):

    print(f"\nChunk {index + 1}")
    print(chunk.page_content)

    print("Metadata:", chunk.metadata)