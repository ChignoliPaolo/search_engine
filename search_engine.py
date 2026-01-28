"""Semantic similarity search engine over tickets."""
import os
import numpy as np
from typing import List, Dict, Any, Tuple

import config
import database


def _get_model():
    """Load the embedding model (lazy)."""
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer(config.EMBEDDING_MODEL)


def _load_or_compute_embeddings() -> Tuple[np.ndarray, List[Dict]]:
    """Load embeddings from file if present, otherwise compute and save them."""
    tickets = database.get_all_tickets()
    if not tickets:
        return np.array([]), []

    texts = [t.get("searchable_text") or f"{t.get('title', '')} {t.get('description', '')}" for t in tickets]

    if os.path.exists(config.EMBEDDINGS_PATH):
        try:
            embeddings = np.load(config.EMBEDDINGS_PATH)
            if len(embeddings) == len(tickets):
                return embeddings, tickets
        except Exception:
            pass

    model = _get_model()
    embeddings = model.encode(texts, show_progress_bar=False)
    np.save(config.EMBEDDINGS_PATH, embeddings)
    return embeddings, tickets


def search(query: str, top_k: int = None) -> List[Tuple[Dict[str, Any], float]]:
    """
    Search for tickets most similar to the query by semantic similarity.
    Returns a list of (ticket, score) sorted by score descending.
    """
    top_k = top_k or config.TOP_K_RESULTS
    embeddings, tickets = _load_or_compute_embeddings()
    if not tickets:
        return []

    model = _get_model()
    q_emb = model.encode([query], show_progress_bar=False)
    q_emb = q_emb / (np.linalg.norm(q_emb) + 1e-9)
    doc_norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
    doc_norms[doc_norms == 0] = 1e-9
    norms = embeddings / doc_norms
    scores = np.dot(norms, q_emb.T).flatten()
    top_indices = np.argsort(scores)[::-1][:top_k]
    return [(tickets[i], float(scores[i])) for i in top_indices]


def rebuild_embeddings() -> int:
    """Recompute and save embeddings (after DB update). Returns the number of indexed documents."""
    path = config.EMBEDDINGS_PATH
    if os.path.exists(path):
        os.remove(path)
    embeddings, tickets = _load_or_compute_embeddings()
    return len(tickets)
