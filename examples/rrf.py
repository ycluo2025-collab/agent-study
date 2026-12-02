from collections import defaultdict

def rrf(rankings, k=60, limit=10):
    if k <= 0 or limit < 0:
        raise ValueError("invalid k or limit")
    scores = defaultdict(float)
    for ranking in rankings:
        seen = set()
        rank = 0
        for doc_id in ranking:
            if doc_id in seen:
                continue
            seen.add(doc_id)
            rank += 1
            scores[doc_id] += 1.0 / (k + rank)
    return sorted(scores.items(),
                  key=lambda x: (-x[1], x[0]))[:limit]
