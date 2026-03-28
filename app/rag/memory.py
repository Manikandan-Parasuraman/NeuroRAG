import redis
import json

r = redis.Redis(host="redis", port=6379, decode_responses=True)


def get_memory(session_id):
    data = r.get(session_id)
    return json.loads(data) if data else []


def update_memory(session_id, q, a):
    history = get_memory(session_id)
    history.append({"q": q, "a": a})
    r.set(session_id, json.dumps(history))