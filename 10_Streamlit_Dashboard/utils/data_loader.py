from pathlib import Path
import pandas as pd

APP_DIR = Path(__file__).resolve().parent
DATA_DIR = APP_DIR / "data"

CANONICAL_FILE = DATA_DIR / "ucl_canonical_matches_2010_2026.csv"
MODEL_DATASET_FILE = DATA_DIR / "ucl_model_dataset_v2.csv"

def load_canonical_data():
    if not CANONICAL_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {CANONICAL_FILE}")
    return pd.read_csv(CANONICAL_FILE)

def load_model_dataset():
    if not MODEL_DATASET_FILE.exists():
        raise FileNotFoundError(f"Model dataset not found: {MODEL_DATASET_FILE}")
    return pd.read_csv(MODEL_DATASET_FILE)
