from pathlib import Path

def load_document():
    documents = {}
    folder = Path("knowledge")
    for file in folder.glob("*.txt"):
        documents[file.name] = file.read_text(encoding="utf-8")
    return documents

def retrieve_context(question: str):
    documents = load_document()

    words = question.lower().split()

    for doc_name, content in documents.items():

        if any(word in content.lower() for word in words):
            return doc_name, content

    return None, None