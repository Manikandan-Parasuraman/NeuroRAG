from .retriever import vector_search
from .hybrid_search import bm25_search
from .reranker import rerank
from .generator import generate
from .memory import get_memory, update_memory


def rag_pipeline(query, session_id=None):
    vec = vector_search(query)
    bm = bm25_search(query)

    combined = vec + bm
    ranked = rerank(query, combined)

    context = " ".join(ranked[:3])

    history = get_memory(session_id) if session_id else []
    history_text = " ".join([f"Q:{h['q']} A:{h['a']}" for h in history])

    final_context = history_text + context

    answer = generate(final_context, query)

    if session_id:
        update_memory(session_id, query, answer)

    return answer