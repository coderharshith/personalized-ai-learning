import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from src.config import MODEL_DIR

REG_MODEL_PATH = f"{MODEL_DIR}/regressor_rf.joblib"


def fit_regressor(train_df: pd.DataFrame, target_col: str = "future_score"):
    X = train_df.drop(columns=[target_col])
    y = train_df[target_col]
    model = RandomForestRegressor(n_estimators=300, random_state=42)
    model.fit(X, y)
    joblib.dump(model, REG_MODEL_PATH)
    return model


def predict_scores(df: pd.DataFrame):
    model = joblib.load(REG_MODEL_PATH)
    return model.predict(df)