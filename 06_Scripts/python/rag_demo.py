#!/usr/bin/env python3
"""
Simple no-dependency RAG demo:
- tokenizes a tiny in-memory corpus
- retrieves top-k docs by cosine similarity over term-frequency vectors
- prints a mock "generated" answer using retrieved context

中文说明：
- 这是一个零依赖的最小 RAG 示例，用于演示“检索 + 生成”的基本流程。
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
    # 中文注释：简化分词，按空格切分并去掉常见标点
    return [t.strip(".,!?;:()[]{}\"'").lower() for t in text.split() if t.strip()]

def to_tf_vector(text: str) -> Counter:
    return Counter(tokenize(text))

def cosine(a: Counter, b: Counter) -> float:
    # 中文注释：使用词频向量计算余弦相似度，模拟最基础检索打分
    common = set(a.keys()) & set(b.keys())
    num = sum(a[t] * b[t] for t in common)
    den_a = sqrt(sum(v * v for v in a.values()))
    den_b = sqrt(sum(v * v for v in b.values()))
    if den_a == 0 or den_b == 0:
        return 0.0
    return num / (den_a * den_b)

def retrieve(query: str, top_k: int = 2) -> List[Tuple[str, float, str]]:
    # 中文注释：对全部文档打分并返回前 top_k 条
    qv = to_tf_vector(query)
    scored = []
    for doc_id, content in DOCS.items():
        score = cosine(qv, to_tf_vector(content))
        scored.append((doc_id, score, content))
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[:top_k]

def generate_answer(query: str, contexts: List[Tuple[str, float, str]]) -> str:
    # 中文注释：这里用拼接上下文代替真实 LLM 调用，仅用于流程演示
    snippets = " ".join([c[2] for c in contexts])
    return f"Q: {query}\nA: Based on retrieved context: {snippets}"

def main() -> None:
    # 中文注释：可替换 query 观察不同检索结果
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
