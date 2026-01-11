import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
import os

CLEAN_PATH = "data/processed/taxi_cleaned.csv"
MODEL_PATH = "models/taxi_model.pkl"

def train_model():
    os.makedirs("models", exist_ok=True)
    df = pd.read_csv(CLEAN_PATH)
    X = df[["trip_distance"]]
    y = df["fare_amount"]
    model = LinearRegression()
    model.fit(X, y)
    joblib.dump(model, MODEL_PATH)
    print("Model trained and saved to", MODEL_PATH)

if __name__ == "__main__":
    train_model()
