from pathlib import Path
from pydantic import BaseSettings

class Settings(BaseSettings):
    MODEL_PATH: str = "models/customer_segmentation.joblib"
    LOG_LEVEL: str = "INFO"
    DATA_DIR: str = "data"

settings = Settings()
