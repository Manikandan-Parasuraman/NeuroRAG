from transformers import pipeline
import logging

_llm = None

def _get_llm():
    global _llm
    if _llm is None:
        try:
            _llm = pipeline("text2text-generation", model="google/flan-t5-base")
        except Exception as e:
            logging.warning("LLM pipeline init failed: %s", e)
            _llm = None
    return _llm


def generate(context, question):
    prompt = f"Answer only from context: {context} Question: {question}"
    llm = _get_llm()
    if llm is None:
        return "[LLM not available in this environment]"
    return llm(prompt, max_length=256)[0]['generated_text']