import argparse
import os
import pandas as pd
import numpy as np
import faiss
from tqdm import tqdm
from src.config import FAISS_DIR

INDEX_PATH = os.path.join(FAISS_DIR, "materials.index")
VEC_DIM = 768  # set to your model dim


def fake_embed(text: str) -> np.ndarray:
    # Placeholder: replace with OpenAI or other embedding model
    rng = np.random.default_rng(abs(hash(text)) % (2**32))
    return rng.random(VEC_DIM).astype("float32")


def build_from_csv(csv_path: str):
    df = pd.read_csv(csv_path)
    return _build_from_df(df)


def build_from_db():
    from src.db.db import load_dataframe
    df = load_dataframe("SELECT id, title, topic, url, content FROM materials")
    return _build_from_df(df)


def _build_from_df(df: pd.DataFrame):
    os.makedirs(FAISS_DIR, exist_ok=True)
    index = faiss.IndexFlatIP(VEC_DIM)
    vectors = []
    ids = []
    for _, row in tqdm(df.iterrows(), total=len(df)):
        vec = fake_embed((row["title"] or "") + " " + (row["content"] or ""))
        vectors.append(vec)
        ids.append(int(row["id"]))
    mat = np.vstack(vectors)
    faiss.normalize_L2(mat)
    index.add(mat)
    faiss.write_index(index, INDEX_PATH)
    np.save(os.path.join(FAISS_DIR, "ids.npy"), np.array(ids))
    print(f"Indexed {len(ids)} materials → {INDEX_PATH}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-db", action="store_true")
    ap.add_argument("--from-csv", type=str, default=None)
    args = ap.parse_args()
    if args.from_db:
        build_from_db()
    elif args.from_csv:
        build_from_csv(args.from_csv)
    else:
        raise SystemExit("Provide --from-db or --from-csv <path>")


if __name__ == "__main__":
    main()