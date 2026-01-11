import pandas as pd
import joblib
import os
import boto3

MODEL_PATH = "models/taxi_model.pkl"
CLEAN_PATH = "data/processed/taxi_cleaned.csv"
PRED_PATH = "predictions/taxi_predictions.csv"
BUCKET_NAME = "ml-pipeline-nyc-taxi-pranayshukla"
S3_KEY = "predictions/taxi_predictions.csv"

def predict():
    os.makedirs("predictions", exist_ok=True)
    df = pd.read_csv(CLEAN_PATH)
    model = joblib.load(MODEL_PATH)
    df["predicted_fare"] = model.predict(df[["trip_distance"]])
    df.to_csv(PRED_PATH, index=False)
    print("Predictions saved to", PRED_PATH)

    # Upload predictions to S3
    s3 = boto3.client("s3")
    s3.upload_file(PRED_PATH, BUCKET_NAME, S3_KEY)
    print("Predictions uploaded to S3")

if __name__ == "__main__":
    predict()
