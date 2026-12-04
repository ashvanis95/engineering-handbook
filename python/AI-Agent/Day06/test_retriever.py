from .retriever import load_document, retrieve_context

# documents = load_document()
# for name, text in documents.items():
#     print(f"File: {name}")
#     print(f"Text: {text}")
#     print("-" * 50)
    
print(retrieve_context("database"))