import argparse
import joblib
from sklearn.pipeline import Pipeline
from sklearn.cluster import KMeans
from .preprocessing import load_and_clean, split_data
from .features import build_feature_pipeline
from .logger import logger

def train_cluster(args):
    df = load_and_clean(args.data)
    numeric = [c for c in ['age','income','annual_spend'] if c in df.columns]
    pre = build_feature_pipeline(numeric, [])
    pipe = Pipeline(steps=[('pre', pre), ('kmeans', KMeans(n_clusters=4, random_state=42))])
    logger.info('Training clustering model...')
    # For pipeline.fit, pass numeric DataFrame slice
    X = df[numeric]
    pipe.fit(X)
    joblib.dump(pipe, args.out)
    logger.info(f'Saved model to {args.out}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--data', required=True)
    parser.add_argument('--out', required=True)
    args = parser.parse_args()
    train_cluster(args)
