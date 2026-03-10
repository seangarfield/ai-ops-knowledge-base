#!/usr/bin/env python3
"""
Simple no-dependency RAG demo:
- tokenizes a tiny in-memory corpus
- retrieves top-k docs by cosine similarity over term-frequency vectors
- prints a mock "generated" answer using retrieved context
"""

from collections import Counter
from math import sqrt
from typing import Dict, List, Tuple

DOCS: Dict[str, str] = {
    "doc1": "RAG combines retrieval with generation to improve factual grounding.",
    "doc2": "Vector databases index embeddings for semantic search.",
    "doc3": "Chunking strategy affects recall and final answer quality.",
    "doc4": "AI operations requires monitoring, runbooks, and incident workflows.",
}

def tokenize(text: str) -> List[str]:
    return [t.strip(".,!?;:()[]{}\"'").lower() for t in text.split() if t.strip()]

def to_tf_vector(text: str) -> Counter:
    return Counter(tokenize(text))

def cosine(a: Counter, b: Counter) -> float:
    common = set(a.keys()) & set(b.keys())
    num = sum(a[t] * b[t] for t in common)
    den_a = sqrt(sum(v * v for v in a.values()))
    den_b = sqrt(sum(v * v for v in b.values()))
    if den_a == 0 or den_b == 0:
        return 0.0
    return num / (den_a * den_b)

def retrieve(query: str, top_k: int = 2) -> List[Tuple[str, float, str]]:
    qv = to_tf_vector(query)
    scored = []
    for doc_id, content in DOCS.items():
        score = cosine(qv, to_tf_vector(content))
        scored.append((doc_id, score, content))
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[:top_k]

def generate_answer(query: str, contexts: List[Tuple[str, float, str]]) -> str:
    snippets = " ".join([c[2] for c in contexts])
    return f"Q: {query}\nA: Based on retrieved context: {snippets}"

def main() -> None:
    query = "How does RAG improve AI operations?"
    top_k = 2
    results = retrieve(query, top_k=top_k)

    print("Query:", query)
    print(f"\nTop {top_k} Retrieved Documents:")
    for doc_id, score, content in results:
        print(f"- {doc_id} (score={score:.4f}): {content}")

    print("\nGenerated Answer:")
    print(generate_answer(query, results))

if __name__ == "__main__":
    main()
