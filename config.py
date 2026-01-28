"""Search engine configuration."""
import os

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
DB_PATH = os.path.join(DATA_DIR, "tickets.db")
EMBEDDINGS_PATH = os.path.join(DATA_DIR, "embeddings.npy")

# Embedding model (lightweight, multilingual)
EMBEDDING_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

# Search
TOP_K_RESULTS = 10
