#!/bin/bash

source venv/bin/activate

echo "Starting ML Pipeline..."

python src/ingestion.py || exit 1
python src/cleaning.py || exit 1
python src/train.py || exit 1
python src/predict.py || exit 1

echo "ML Pipeline completed successfully!"
