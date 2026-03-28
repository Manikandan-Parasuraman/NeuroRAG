import chromadb
from chromadb.config import Settings

client = chromadb.Client(Settings(
    chroma_api_impl="local",
    persist_directory="./chroma_db",
    anonymized_telemetry=False
))
collection = client.get_or_create_collection("docs")

def vector_search(query, k=3):
    return collection.query(query_texts=[query], n_results=k).get("documents", [])