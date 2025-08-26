import pandas as pd
from sklearn.model_selection import train_test_split
from .logger import logger

def load_and_clean(path: str):
    logger.info(f"Loading dataset from {path}")
    df = pd.read_csv(path)
    df = df.drop_duplicates()
    if 'customer_id' in df.columns:
        df = df.dropna(subset=['customer_id'])
    # simple fills
    if 'income' in df.columns:
        df['income'] = df['income'].fillna(df['income'].median())
    if 'age' in df.columns:
        df['age'] = df['age'].fillna(df['age'].median())
    return df

def split_data(df, test_size=0.2, random_state=42):
    train, test = train_test_split(df, test_size=test_size, random_state=random_state)
    return train, test
