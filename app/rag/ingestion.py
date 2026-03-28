import os
from pypdf import PdfReader


def load_docs(folder="data"):
    docs = []
    for file in os.listdir(folder):
        if file.endswith(".pdf"):
            reader = PdfReader(os.path.join(folder, file))
            for page in reader.pages:
                docs.append(page.extract_text())
    return docs