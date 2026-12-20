# Elasticsearch Vector Search

## Project Overview

This project implements an end-to-end semantic search pipeline using Amazon beauty product reviews and product metadata.

The pipeline prepares the datasets, generates dense vector embeddings using a pretrained Sentence Transformer model, indexes the documents into Elasticsearch, and retrieves the most semantically relevant results using cosine similarity.

## Technologies

- Python 3.12
- Pandas
- uv
- PyTorch (CPU)
- Sentence Transformers
- Elasticsearch 8.16.1
- Kibana 8.16.1
- Docker and Docker Compose
- Git and GitHub

## Data Preparation

The input datasets contain:

- 540 review records
- 524 product metadata records

The datasets are merged using a LEFT JOIN between the review ASIN and metadata parent ASIN fields.

Records with missing product titles or categories are removed, resulting in 500 valid records.

The review title, review text, and product title are concatenated to create a combined text field for embedding generation.

## Embedding Generation

The pretrained `all-MiniLM-L6-v2` Sentence Transformer model is used to generate 384-dimensional dense vector embeddings.

The final embedding matrix has a shape of `(500, 384)`.

## Elasticsearch Indexing

An Elasticsearch index named `beauty_reviews` is created with the following fields:

| Field | Data Type |
|---|---|
| product_title | text |
| review_title | text |
| review_text | text |
| rating | float |
| main_category | keyword |
| embedding | dense_vector |

The embedding field is configured with 384 dimensions and cosine similarity.

All 500 documents are successfully indexed using the Elasticsearch Bulk API.

## Vector Search

Search queries are converted into embeddings using the same Sentence Transformer model.

Elasticsearch performs exact vector similarity search using the `script_score` query and cosine similarity.

The top three results are retrieved for each of the following queries:

- moisturizing face cream
- long lasting lipstick
- anti-aging serum
- gentle shampoo for sensitive scalp

## Search Results

| Query | Rank 1 | Rank 2 | Rank 3 |
|---|---:|---:|---:|
| moisturizing face cream | 0.6831 | 0.6560 | 0.6122 |
| long lasting lipstick | 0.5898 | 0.5767 | 0.5660 |
| anti-aging serum | 0.5378 | 0.4913 | 0.4655 |
| gentle shampoo for sensitive scalp | 0.5419 | 0.5288 | 0.5059 |

The detailed search results are saved in `search_results.txt`.

## Running the Project

1. Place the supplied `reviews.jsonl.gz` and `meta.jsonl.gz` datasets in the `data/` directory.
2. Install the project dependencies: `uv sync`
3. Start Elasticsearch and Kibana: `docker compose up -d`
4. Wait until Elasticsearch is ready.
5. Prepare the data: `uv run python -m vector_search_hw_berkay.prepare_data`
6. Create the Elasticsearch index: `uv run python -m vector_search_hw_berkay.setup_elasticsearch`
7. Generate embeddings for verification: `uv run python -m vector_search_hw_berkay.embeddings`
8. Index the documents: `uv run python -m vector_search_hw_berkay.index_data`
9. Execute the search queries: `uv run python -m vector_search_hw_berkay.search`

The first model execution requires an internet connection to download the pretrained model.

Elasticsearch is available at `http://127.0.0.1:9200`, and Kibana is available at `http://127.0.0.1:5601`.

This configuration disables Elasticsearch authentication for local educational use only.

## Conclusion

The project demonstrates how data engineering, natural language processing, vector embeddings, and search infrastructure can be integrated into a functional semantic search pipeline.