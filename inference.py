import joblib
import time
from .logger import logger
import pandas as pd

def predict_single(features: dict, model_path: str):
    start = time.time()
    model = joblib.load(model_path)
    logger.info('Loaded model for inference')
    df = pd.DataFrame([features])
    # model expects numeric columns used at training
    preds = model.predict(df[model.named_steps['pre'].transformers_[0][2]])
    latency = time.time() - start
    logger.info(f'Inference latency: {latency:.4f}s')
    return int(preds[0]), latency
