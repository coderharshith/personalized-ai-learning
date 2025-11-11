import argparse
import pandas as pd
from src.models.prediction import fit_regressor
from src.training.utils import make_training_frame_from_db


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-db", action="store_true")
    ap.add_argument("--csv", type=str, default=None)
    ap.add_argument("--target", type=str, default="future_score")
    args = ap.parse_args()

    if args.from_db:
        base = make_training_frame_from_db()
        # Toy target: next-term expectation as avg_quiz_score + 5
        df = base.copy()
        df[args.target] = df["avg_quiz_score"].clip(0, 100) * 0.9 + 5
    elif args.csv:
        df = pd.read_csv(args.csv)
    else:
        raise SystemExit("Provide --from-db or --csv path")

    model = fit_regressor(df.drop(columns=["student_id"]), target_col=args.target)
    print("Regressor trained and saved.")


if __name__ == "__main__":
    main()