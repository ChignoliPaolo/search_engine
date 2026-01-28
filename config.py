"""Configurazione del motore di ricerca."""
import os

# Percorsi
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
DB_PATH = os.path.join(DATA_DIR, "tickets.db")
EMBEDDINGS_PATH = os.path.join(DATA_DIR, "embeddings.npy")

# Modello per embeddings (leggero, multilingue)
EMBEDDING_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

# Ricerca
TOP_K_RESULTS = 10
