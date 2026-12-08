from pathlib import Path
import json
import joblib

APP_DIR = Path(__file__).resolve().parents[1]
REGISTRY_PATH = APP_DIR / "models" / "model_registry.json"

def load_registry():
    with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def load_models():
    registry = load_registry()
    loaded = {}

    for name, info in registry["models"].items():
        if not info.get("loaded"):
            continue

        path = Path(info["file"])
        if not path.exists():
            raise FileNotFoundError(
                f"Model artifact unavailable: {path}"
            )

        loaded[name] = joblib.load(path)

    return loaded

def get_feature_schema(model_name):
    registry = load_registry()
    info = registry["models"].get(model_name)

    if not info:
        raise KeyError(f"Unknown model: {model_name}")

    features = info.get("feature_names")

    if not features:
        raise RuntimeError(
            f"Feature schema unavailable for {model_name}. "
            "Do not guess feature order."
        )

    return features
