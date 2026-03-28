import requests

OLLAMA_API_URL = "http://localhost:11434/api/generate"


def _get_llm():
    return True  # Placeholder to indicate Ollama is used


def generate(context, question):
    prompt = f"Answer only from context: {context} Question: {question}"
    try:
        response = requests.post(
            OLLAMA_API_URL,
            json={"model": "free", "prompt": prompt},
            timeout=10
        )
        response.raise_for_status()
        return response.json().get("output", "[No response from Ollama]")
    except Exception as e:
        logging.warning("Ollama request failed: %s", e)
        return "[LLM not available in this environment]"