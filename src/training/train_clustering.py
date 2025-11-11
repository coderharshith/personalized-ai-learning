import argparse
import pandas as pd
from src.models.clustering import fit_kmeans
from src.training.utils import make_training_frame_from_db


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-db", action="store_true")
    ap.add_argument("--csv", type=str, default=None)
    ap.add_argument("--k", type=int, default=3)
    args = ap.parse_args()

    if args.from_db:
        df = make_training_frame_from_db()
    elif args.csv:
        df = pd.read_csv(args.csv)
    else:
        raise SystemExit("Provide --from-db or --csv path")

    labels = fit_kmeans(df, k=args.k)
    print({"clusters": int(labels.max()+1), "samples": len(labels)})


if __name__ == "__main__":
    main()