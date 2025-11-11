import pandas as pd
from sklearn.preprocessing import StandardScaler


NUMERIC_FEATURES = [
"avg_quiz_score", "attendance_rate", "reading_time_min", "assignments_completed"
]

def load_student_frame(df: pd.DataFrame) -> pd.DataFrame:
# Ensure required columns exist
    missing = [c for c in NUMERIC_FEATURES if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    return df[NUMERIC_FEATURES].copy()

def fit_scale(df: pd.DataFrame):
    scaler = StandardScaler()
    X = scaler.fit_transform(df)
    return scaler, X

def transform_scale(df: pd.DataFrame, scaler: StandardScaler):
    return scaler.transform(df)