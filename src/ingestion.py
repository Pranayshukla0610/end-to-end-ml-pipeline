import boto3
import os

BUCKET_NAME = "ml-pipeline-nyc-taxi-pranayshukla"
S3_KEY = "raw-data/taxi_sample.csv"
LOCAL_PATH = "data/raw/taxi_sample.csv"

def download_data():
    os.makedirs("data/raw", exist_ok=True)
    s3 = boto3.client("s3")
    s3.download_file(BUCKET_NAME, S3_KEY, LOCAL_PATH)
    print("Data downloaded from S3")

if __name__ == "__main__":
    download_data()
