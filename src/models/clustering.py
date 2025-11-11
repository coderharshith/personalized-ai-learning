import joblib
import pandas as pd
from sklearn.cluster import KMeans
from src.utils.preprocessing import load_student_frame, fit_scale
from src.config import MODEL_DIR

CLUSTER_MODEL_PATH = f"{MODEL_DIR}/cluster_kmeans.joblib"
SCALER_PATH = f"{MODEL_DIR}/scaler.joblib"


def fit_kmeans(df: pd.DataFrame, k: int = 3):
    Xdf = load_student_frame(df)
    scaler, X = fit_scale(Xdf)
    model = KMeans(n_clusters=k, n_init=10, random_state=42)
    labels = model.fit_predict(X)
    joblib.dump(model, CLUSTER_MODEL_PATH)
    joblib.dump(scaler, SCALER_PATH)
    return labels


def predict_cluster(df: pd.DataFrame):
    model = joblib.load(CLUSTER_MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    Xdf = load_student_frame(df)
    X = scaler.transform(Xdf)
    return model.predict(X)