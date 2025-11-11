from sklearn.metrics import silhouette_score, mean_squared_error
import numpy as np

def clustering_quality(X, labels):
    return float(silhouette_score(X, labels))

def regression_rmse(y_true, y_pred):
    return float(np.sqrt(mean_squared_error(y_true, y_pred)))