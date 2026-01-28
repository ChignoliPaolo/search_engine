"""Motore di ricerca per similarità semantica sui ticket."""
import os
import numpy as np
from typing import List, Dict, Any, Tuple

import config
import database


def _get_model():
    """Carica il modello di embedding (lazy)."""
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer(config.EMBEDDING_MODEL)


def _load_or_compute_embeddings() -> Tuple[np.ndarray, List[Dict]]:
    """Carica embeddings da file se presenti, altrimenti li calcola e salva."""
    tickets = database.get_all_tickets()
    if not tickets:
        return np.array([]), []

    texts = [t.get("testo_ricercabile") or f"{t.get('titolo', '')} {t.get('descrizione', '')}" for t in tickets]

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
    Cerca i ticket più simili alla query per similarità semantica.
    Restituisce lista di (ticket, score) ordinata per score decrescente.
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
    """Ricalcola e salva gli embeddings (dopo aggiornamento DB). Restituisce il numero di documenti indicizzati."""
    path = config.EMBEDDINGS_PATH
    if os.path.exists(path):
        os.remove(path)
    embeddings, tickets = _load_or_compute_embeddings()
    return len(tickets)
