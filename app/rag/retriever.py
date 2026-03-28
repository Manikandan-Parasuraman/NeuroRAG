import chromadb
from chromadb.config import Settings
import logging

try:
    client = chromadb.Client(Settings(chroma_api_impl="local", persist_directory="./chroma_db"))
    collection = client.get_or_create_collection("docs")
except Exception as e:
    logging.warning("ChromaDB init failed, using dummy collection: %s", e)

    class _DummyCollection:
        def query(self, *args, **kwargs):
            return {"documents": [[]]}

    collection = _DummyCollection()


def vector_search(query, k=3):
    return collection.query(query_texts=[query], n_results=k)["documents"][0]