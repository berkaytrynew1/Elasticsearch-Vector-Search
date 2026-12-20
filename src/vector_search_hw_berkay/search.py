from pathlib import Path
from elasticsearch import Elasticsearch
from sentence_transformers import SentenceTransformer
from vector_search_hw_berkay.embeddings import get_model
from vector_search_hw_berkay.setup_elasticsearch import get_client, INDEX_NAME

QUERIES = ["moisturizing face cream", "long lasting lipstick", "anti-aging serum", "gentle shampoo for sensitive scalp"]

def vector_search(es: Elasticsearch, model: SentenceTransformer, query: str, top_k: int = 3) -> list:

    query_vector = model.encode(query).tolist()

    response = es.search(
        index=INDEX_NAME,
        size=top_k,
        source_excludes=["embedding"],
        query={
            "script_score": {
                "query": {
                    "match_all": {}
                },
                "script": {
                    "source": "cosineSimilarity(params.query_vector, 'embedding') + 1.0",
                    "params": {
                        "query_vector": query_vector
                    }
                }
            }
        }
    )

    return response["hits"]["hits"]


def main() -> None:
    es = get_client()
    model = get_model()

    output = []

    for query in QUERIES:
        results = vector_search(es, model, query)

        output.append("=" * 80)
        output.append(f"Query: {query}")
        output.append("=" * 80)

        for rank, hit in enumerate(results, start=1):
            source = hit["_source"]
            similarity = hit["_score"] - 1.0

            output.append(f"\nRank: {rank}")
            output.append(f"Cosine Similarity: {similarity:.4f}")
            output.append(f"Product Title: {source['product_title']}")
            output.append(f"Review Title: {source['review_title']}")
            output.append(f"Review Text: {source['review_text']}")
            output.append(f"Rating: {source['rating']}")
            output.append(f"Category: {source['main_category']}")

        output.append("")

    report = "\n".join(output)

    print(report)

    Path("search_results.txt").write_text(report, encoding="utf-8")

    print("\nResults saved to search_results.txt")


if __name__ == "__main__":
    main()
