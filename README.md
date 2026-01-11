# End-to-End ML Pipeline on AWS (Without SageMaker)

## Overview
This project demonstrates a complete end-to-end machine learning pipeline deployed on AWS using EC2 and S3 without SageMaker.

## Architecture
- EC2 for compute
- S3 for data and artifact storage
- Python for ML pipeline
- Scikit-learn for model training

## Pipeline Steps
1. Data Ingestion from S3
2. Data Cleaning & Feature Filtering
3. Model Training (Linear Regression)
4. Prediction Generation
5. Uploading Predictions to S3

## How to Run
```bash
./run_pipeline.sh
