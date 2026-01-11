import pandas as pd
import os

RAW_PATH = "data/raw/taxi_sample.csv"
CLEAN_PATH = "data/processed/taxi_cleaned.csv"

def clean_data():
    os.makedirs("data/processed", exist_ok=True)
    df = pd.read_csv(RAW_PATH)
    df = df.dropna()
    df = df[df["trip_distance"] > 0]
    df.to_csv(CLEAN_PATH, index=False)
    print("Data cleaned and saved to", CLEAN_PATH)

if __name__ == "__main__":
    clean_data()
