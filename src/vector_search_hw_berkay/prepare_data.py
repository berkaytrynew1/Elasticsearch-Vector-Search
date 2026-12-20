import pandas as pd

def prepare_data() -> pd.DataFrame:

    # Load datasets
    reviews_df = pd.read_json("data/reviews.jsonl.gz", lines=True, compression="gzip")

    meta_df = pd.read_json("data/meta.jsonl.gz", lines=True, compression="gzip")

    print(f"Reviews: {len(reviews_df)}")
    print(f"Metadata: {len(meta_df)}")

    # Select required columns
    reviews_df = reviews_df[["asin", "title", "text", "rating"]]
    meta_df = meta_df[["parent_asin", "title", "main_category"]]

    # Rename columns
    reviews_df = reviews_df.rename(columns={"title": "review_title", "text": "review_text"})

    meta_df = meta_df.rename(columns={"title": "product_title"})

    # Left join
    merged_df = reviews_df.merge(meta_df, how="left", left_on="asin", right_on="parent_asin", validate="many_to_one")

    print(f"After LEFT JOIN: {len(merged_df)}")

    # Drop unmatched records
    clean_df = merged_df.dropna(subset=["product_title", "main_category"]).copy()

    print(f"After dropping missing records: {len(clean_df)}")

    # Create combined text
    clean_df["combined_text"] = clean_df["review_title"] + " " + clean_df["review_text"] + " " + clean_df["product_title"]

    return clean_df


if __name__ == "__main__":
    df = prepare_data()

    print(f"\nFinal shape: {df.shape}")

    print("\nCombined text sample:")
    print(df["combined_text"].iloc[0])