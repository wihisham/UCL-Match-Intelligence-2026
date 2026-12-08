import pandas as pd
from utils.model_loader import load_models, get_feature_schema

def prepare_features(model_name, input_data):
    """
    Accepts a dictionary or one-row DataFrame.
    Enforces the saved model's exact feature order.
    """
    feature_names = get_feature_schema(model_name)

    if isinstance(input_data, dict):
        row = input_data
    elif isinstance(input_data, pd.DataFrame):
        if len(input_data) != 1:
            raise ValueError("Exactly one prediction row is required.")
        row = input_data.iloc[0].to_dict()
    else:
        raise TypeError("Input must be a dictionary or DataFrame.")

    missing = [f for f in feature_names if f not in row]

    if missing:
        raise ValueError(
            f"Missing required features for {model_name}: {missing}"
        )

    X = pd.DataFrame(
        [[row[f] for f in feature_names]],
        columns=feature_names
    )

    if X.isnull().any().any():
        raise ValueError("Input contains missing feature values.")

    return X

def predict_match(input_data):
    """
    Produces model outputs.
    Does not calculate or invent missing input features.
    """
    models = load_models()
    results = {}

    if "match_result" in models:
        X = prepare_features("match_result", input_data)
        model = models["match_result"]

        probabilities = model.predict_proba(X)[0]
        classes = model.classes_

        results["match_result"] = {
            str(label): float(probability)
            for label, probability in zip(classes, probabilities)
        }

    for name in ("home_goals", "away_goals", "total_goals"):
        if name not in models:
            continue

        X = prepare_features(name, input_data)
        prediction = models[name].predict(X)[0]

        results[name] = float(prediction)

    return results
