from fastapi import FastAPI
from app.rag.pipeline import rag_pipeline

app = FastAPI()

@app.post("/query")
def query(data: dict):
    return {"answer": rag_pipeline(data["question"]) }

@app.post("/chat")
def chat(data: dict):
    return {"answer": rag_pipeline(data["question"], data.get("session_id"))}