from app.services.document_loader import load_pdf

documents = load_pdf("data/sample.pdf")

print("Total Pages:", len(documents))

for document in documents:

    print("\nPage Content:")
    print(document.page_content)

    print("\nMetadata:")
    print(document.metadata)