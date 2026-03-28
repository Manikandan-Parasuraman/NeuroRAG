from rank_bm25 import BM25Okapi

bm25 = None
corpus = []


def build_bm25(docs):
    global bm25, corpus
    corpus = [doc.split() for doc in docs]
    bm25 = BM25Okapi(corpus)


def bm25_search(query, k=3):
    if bm25 is None:
        return []
    scores = bm25.get_scores(query.split())
    ranked = sorted(enumerate(scores), key=lambda x: x[1], reverse=True)
    return [" ".join(corpus[i]) for i,_ in ranked[:k]]