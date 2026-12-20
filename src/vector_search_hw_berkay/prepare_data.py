import pandas as pd

reviews_df = pd.read_json("data/reviews.jsonl.gz", lines=True, compression="gzip")

meta_df = pd.read_json("data/meta.jsonl.gz", lines=True, compression="gzip")

print("REVIEWS DATASET")
print(f"Shape: {reviews_df.shape}")
print(f"Columns: {reviews_df.columns.tolist()}")
print(reviews_df.head(3))

print("\nMETADATA DATASET")
print(f"Shape: {meta_df.shape}")
print(f"Columns: {meta_df.columns.tolist()}")
print(meta_df.head(3))