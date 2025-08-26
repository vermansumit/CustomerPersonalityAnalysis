# Customer Personality Analysis

This is an end-to-end project scaffold for Customer Personality Analysis.
It contains code for data preprocessing, modeling, inference API (FastAPI),
sample dataset, tests, documentation placeholders, Dockerfile, and CI workflow.

## Quickstart
1. Create and activate a virtualenv:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Train (example):
   ```bash
   python -m src.modeling --data data/sample_customers.csv --out models/customer_segmentation.joblib
   ```
3. Run API:
   ```bash
   uvicorn src.api:app --reload --host 0.0.0.0 --port 8000
   ```
4. Test prediction:
   ```bash
   curl -X POST "http://127.0.0.1:8000/predict" -H "Content-Type: application/json" -d '{"age":45,"income":65000,"annual_spend":12000}'
   ```
