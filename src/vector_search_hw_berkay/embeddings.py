from sentence_transformers import SentenceTransformer

from vector_search_hw_berkay.prepare_data import prepare_data


MODEL_NAME = "all-MiniLM-L6-v2"


def get_model() -> SentenceTransformer:
    return SentenceTransformer(MODEL_NAME, device="cpu")


if __name__ == "__main__":
    df = prepare_data()

    model = get_model()

    texts = df["combined_text"].tolist()

    embeddings = model.encode(texts, batch_size=32, show_progress_bar=True)

    print(f"\nEmbeddings shape: {embeddings.shape}")
    print(f"First embedding sample: {embeddings[0][:5]}")