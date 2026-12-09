from pathlib import Path
import json
import joblib

APP_DIR = Path(__file__).resolve().parents[1]
MODEL_DIR = APP_DIR / "models"
REGISTRY_PATH = MODEL_DIR / "model_registry.json"


def load_registry():
    if not REGISTRY_PATH.exists():
        raise FileNotFoundError(f"Model registry not found: {REGISTRY_PATH}")
    with REGISTRY_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def get_feature_schema(model_name):
    registry = load_registry()
    info = registry.get("models", {}).get(model_name)

    if not info:
        raise KeyError(f"Unknown model: {model_name}")

    features = info.get("feature_names")
    expected_count = info.get("n_features")

    if not features:
        raise RuntimeError(
            f"Feature schema unavailable for {model_name}. "
            "Do not guess feature order."
        )
    if expected_count is not None and len(features) != expected_count:
        raise RuntimeError(
            f"Registry schema count mismatch for {model_name}: "
            f"{len(features)} names vs {expected_count} expected."
        )

    return features


def load_models():
    registry = load_registry()
    loaded = {}

    for name, info in registry.get("models", {}).items():
        if not info.get("loaded"):
            continue

        # Resolve artifacts relative to this dashboard package. This avoids
        # machine-specific Google Drive paths in deployed environments.
        filename = Path(info.get("file", "")).name
        if not filename:
            raise ValueError(f"Model filename missing in registry entry: {name}")

        path = (MODEL_DIR / filename).resolve()
        if path.parent != MODEL_DIR.resolve():
            raise ValueError(f"Unsafe model artifact path for {name}: {path}")
        if not path.is_file():
            raise FileNotFoundError(f"Model artifact unavailable for {name}: {path}")

        model = joblib.load(path)
        expected_count = info.get("n_features")
        actual_count = getattr(model, "n_features_in_", None)
        if expected_count is not None and actual_count is not None:
            if int(actual_count) != int(expected_count):
                raise RuntimeError(
                    f"Feature-count mismatch for {name}: "
                    f"artifact={actual_count}, registry={expected_count}"
                )

        expected_names = info.get("feature_names")
        actual_names = getattr(model, "feature_names_in_", None)
        if expected_names and actual_names is not None:
            if list(actual_names) != list(expected_names):
                raise RuntimeError(f"Feature order mismatch for model: {name}")

        loaded[name] = model

    return loaded
