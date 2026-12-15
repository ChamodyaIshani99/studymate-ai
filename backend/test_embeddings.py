from dotenv import load_dotenv

from app.services.document_loader import load_pdf
from app.services.text_splitter import split_documents
from app.rag.embeddings import (
    get_embedding_model,
    generate_embeddings
)

# Load environment variables
load_dotenv()

# Step 1: Load PDF
documents = load_pdf("data/sample.pdf")

# Step 2: Create chunks
chunks = split_documents(documents)

# Step 3: Generate embeddings
vectors = generate_embeddings(chunks)

# Step 4: Display results
print("Total Chunks:", len(chunks))
print("Total Vectors:", len(vectors))

if vectors:
    print("Vector Dimensions:", len(vectors[0]))
    print("First Vector:", vectors[0][:10])