from elasticsearch.helpers import bulk

from vector_search_hw_berkay.prepare_data import prepare_data
from vector_search_hw_berkay.embeddings import get_model
from vector_search_hw_berkay.setup_elasticsearch import get_client, create_index, INDEX_NAME


def index_data() -> None:
    df = prepare_data()

    model = get_model()
    texts = df["combined_text"].tolist()

    embeddings = model.encode(texts, batch_size=32, show_progress_bar=True)

    es = get_client()
    create_index(es)

    actions = []

    for i, (_, row) in enumerate(df.iterrows()):
        action = {
            "_index": INDEX_NAME,
            "_id": str(i),
            "_source": {
                "product_title": row["product_title"],
                "review_title": row["review_title"],
                "review_text": row["review_text"],
                "rating": float(row["rating"]),
                "main_category": row["main_category"],
                "embedding": embeddings[i].tolist()
            }
        }

        actions.append(action)

    success, failed = bulk(es, actions, stats_only=True)

    es.indices.refresh(index=INDEX_NAME)

    print(f"\nSuccessfully indexed: {success}")
    print(f"Failed: {failed}")
    print(f"Total documents: {es.count(index=INDEX_NAME)['count']}")


if __name__ == "__main__":
    index_data()