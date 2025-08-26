from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from .config import settings
from .inference import predict_single
from .logger import logger
import os

app = FastAPI(title='Customer Personality API')

class Customer(BaseModel):
    age: int = None
    income: float = None
    annual_spend: float = None

@app.post('/predict')
async def predict(customer: Customer):
    features = {k:v for k,v in customer.dict().items() if v is not None}
    model_path = settings.MODEL_PATH
    if not os.path.exists(model_path):
        raise HTTPException(status_code=500, detail='Model artifact not found. Train the model first.')
    seg, latency = predict_single(features, model_path)
    return {'segment': seg, 'latency_sec': latency}
