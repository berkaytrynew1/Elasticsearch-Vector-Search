from elasticsearch import Elasticsearch


ES_HOST = "http://127.0.0.1:9200"
INDEX_NAME = "beauty_reviews"


def get_client() -> Elasticsearch:
    return Elasticsearch(ES_HOST)


def create_index(es: Elasticsearch) -> None:

    settings = {
        "number_of_shards": 1,
        "number_of_replicas": 0
    }

    mappings = {
        "properties": {
            "product_title": {"type": "text"},
            "review_title": {"type": "text"},
            "review_text": {"type": "text"},
            "rating": {"type": "float"},
            "main_category": {"type": "keyword"},
            "embedding": {
                "type": "dense_vector",
                "dims": 384,
                "index": True,
                "similarity": "cosine"
            }
        }
    }

    if es.indices.exists(index=INDEX_NAME):
        print(f"Index '{INDEX_NAME}' already exists.")
        return

    response = es.indices.create(
        index=INDEX_NAME,
        settings=settings,
        mappings=mappings
    )

    print(f"Index creation response: {response}")


if __name__ == "__main__":
    es = get_client()

    if not es.ping():
        raise ConnectionError("Cannot connect to Elasticsearch.")

    print("Connected to Elasticsearch.")

    create_index(es)