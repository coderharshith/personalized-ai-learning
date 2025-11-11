import os
import numpy as np
import faiss
from typing import List, Tuple
from src.config import FAISS_DIR

INDEX_PATH = os.path.join(FAISS_DIR, "materials.index")
IDS_PATH = os.path.join(FAISS_DIR, "ids.npy")


def _load_index():
    index = faiss.read_index(INDEX_PATH)
    ids = np.load(IDS_PATH)
    return index, ids


def _embed_query(query: str) -> np.ndarray:
    # Must mirror ingest fake_embed's dim/statistics
    rng = np.random.default_rng(abs(hash(query)) % (2**32))
    v = rng.random(768).astype("float32")[None, :]
    faiss.normalize_L2(v)
    return v


def search(query: str, k: int = 5) -> List[Tuple[int, float]]:
    index, ids = _load_index()
    qv = _embed_query(query)
    scores, idxs = index.search(qv, k)
    out = []
    for i, score in zip(idxs[0], scores[0]):
        out.append((int(ids[i]), float(score)))
    return out