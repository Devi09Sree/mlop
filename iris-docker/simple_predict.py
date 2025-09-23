import joblib
from sklearn.datasets import load_iris
import numpy as np

try:
    model = joblib.load('iris_model.pkl')
    iris = load_iris()
    sample = iris.data[:3]  # predict first three samples as a quick test
    preds = model.predict(sample)
    print("Predictions for first 3 iris samples:", preds)
except FileNotFoundError:
    print("iris_model.pkl not found. Run model.py to create the model first.")
