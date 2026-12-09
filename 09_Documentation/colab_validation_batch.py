"""Read-only Colab validation batch for UCL Match Intelligence 2026.
Does not write files, retrain models, or modify datasets/artifacts.
Run after mounting Google Drive.
"""
from pathlib import Path
import hashlib
import importlib.util
import json
import sys

import numpy as np
import pandas as pd
import joblib

ROOT = Path("/content/drive/MyDrive/UCL_Match_Intelligence_2026")
CANONICAL_FILE = ROOT / "02_Processed_Data/Canonical_v4/ucl_canonical_matches_2010_2026.csv"
MODEL_DATA_FILE = ROOT / "04_Feature_Engineering/ucl_model_dataset_v2.csv"
DASH = ROOT / "10_Streamlit_Dashboard"
FEATURE_BUILDER_FILE = DASH / "utils/feature_builder.py"
MODEL_DIR = DASH / "models"
REGISTRY_FILE = MODEL_DIR / "model_registry.json"

MODEL_FILES = {
    "match_result": "match_result_logistic_regression_c10.joblib",
    "home_goals": "home_goals_poisson_regression.joblib",
    "away_goals": "away_goals_poisson_regression.joblib",
    "total_goals": "total_goals_dummy_mean.joblib",
}

def check(condition, message):
    status = "PASS" if condition else "FAIL"
    print(f"[{status}] {message}")
    return bool(condition)

def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

print("=" * 78)
print("UCL MATCH INTELLIGENCE 2026 — READ-ONLY VALIDATION BATCH")
print("=" * 78)

required_paths = [CANONICAL_FILE, MODEL_DATA_FILE, REGISTRY_FILE]
missing_paths = [str(p) for p in required_paths if not p.exists()]
if missing_paths:
    raise FileNotFoundError("Required project files missing:\n" + "\n".join(missing_paths))

canonical = pd.read_csv(CANONICAL_FILE)
model_data = pd.read_csv(MODEL_DATA_FILE)
with open(REGISTRY_FILE, "r", encoding="utf-8") as handle:
    registry = json.load(handle)

print("\n1. DATASET STRUCTURE")
check(len(canonical) == 2122, f"Canonical rows = {len(canonical)} (expected 2122)")
check(len(model_data) == 2122, f"Model dataset rows = {len(model_data)} (expected 2122)")
check(canonical["canonical_match_id"].is_unique, "Canonical IDs are unique")
check(model_data["canonical_match_id"].is_unique, "Model dataset IDs are unique")
check(set(canonical["canonical_match_id"]) == set(model_data["canonical_match_id"]),
      "Canonical and model dataset ID sets match")
check(canonical[["match_date", "home_team_id", "away_team_id",
                 "reg_home_goals", "reg_away_goals"]].notna().all().all(),
      "Canonical required fields contain no nulls")

print("\n2. TARGET INTEGRITY")
home = pd.to_numeric(model_data["target_home_goals"], errors="coerce")
away = pd.to_numeric(model_data["target_away_goals"], errors="coerce")
total = pd.to_numeric(model_data["target_total_goals"], errors="coerce")
expected_result = np.select(
    [home > away, home < away],
    ["Home Win", "Away Win"],
    default="Draw"
)
check(np.array_equal(total.to_numpy(), (home + away).to_numpy()),
      "Total-goals target equals home + away goals")
check(np.array_equal(model_data["target_match_result"].astype(str).to_numpy(),
                     expected_result.astype(str)),
      "Match-result labels agree with goal targets")
check((home.ge(0) & away.ge(0)).all(), "No negative goal targets")

print("\n3. MODEL FEATURE CONTRACT")
excluded = {
    "canonical_match_id", "season", "match_date",
    "home_team_id", "away_team_id",
    "home_team_canonical", "away_team_canonical",
}
target_columns = [c for c in model_data.columns if c.startswith("target_")]
dataset_features = [c for c in model_data.columns
                    if c not in excluded and c not in target_columns]
registry_models = registry.get("models", {})
feature_names = registry_models.get("match_result", {}).get("feature_names", [])
check(len(dataset_features) == 48, f"Model dataset predictor count = {len(dataset_features)}")
check(len(feature_names) == 48, f"Registry feature count = {len(feature_names)}")
check(set(dataset_features) == set(feature_names),
      "Registry feature set matches model dataset predictors")
for model_name, info in registry_models.items():
    check(info.get("feature_names") == feature_names,
          f"{model_name}: registry feature order matches match_result")

missing_by_column = model_data[dataset_features].isna().sum()
nonzero_missing = missing_by_column[missing_by_column > 0]
print("Predictor columns with missing values:")
print(nonzero_missing.to_string() if len(nonzero_missing) else "None")

print("\n4. SAVED MODEL ARTIFACTS — LOAD ONLY, NO RETRAINING")
models = {}
for name, filename in MODEL_FILES.items():
    path = MODEL_DIR / filename
    if not path.exists():
        check(False, f"{name}: artifact missing at {path}")
        continue
    try:
        model = joblib.load(path)
        models[name] = model
        model_features = getattr(model, "feature_names_in_", None)
        if model_features is not None:
            schema_ok = list(model_features) == list(feature_names)
        else:
            schema_ok = getattr(model, "n_features_in_", None) == len(feature_names)
        check(schema_ok, f"{name}: artifact loaded; feature schema compatible")
        print(f"  SHA256 {filename}: {sha256(path)}")
        print(f"  Pipeline/class: {type(model).__name__}; steps={getattr(model, 'named_steps', {}) and list(model.named_steps) or 'n/a'}")
    except Exception as exc:
        check(False, f"{name}: load failed: {type(exc).__name__}: {exc}")

print("\n5. FEATURE BUILDER AND FUTURE-FIXTURE SMOKE TEST")
if FEATURE_BUILDER_FILE.exists():
    spec = importlib.util.spec_from_file_location("ucl_feature_builder", FEATURE_BUILDER_FILE)
    feature_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(feature_module)
    build_fixture_features = feature_module.build_fixture_features

    team_counts = pd.concat([
        canonical["home_team_id"].astype(str),
        canonical["away_team_id"].astype(str)
    ]).value_counts()
    if len(team_counts) >= 2:
        home_id, away_id = team_counts.index[:2]
        fixture = build_fixture_features(
            canonical=canonical,
            home_team_id=home_id,
            away_team_id=away_id,
            kickoff_date="2026-12-15",
            season_start_date="2026-09-01",
            feature_names=feature_names,
        )
        check(fixture.shape == (1, 48), f"Feature builder output shape = {fixture.shape}")
        check(list(fixture.columns) == list(feature_names),
              "Feature builder returns the exact saved-model feature order")
        check(np.isinf(fixture.select_dtypes(include=[np.number])).sum().sum() == 0,
              "Feature builder output contains no infinite numeric values")
        print("Feature-builder missing values:", int(fixture.isna().sum().sum()))

        for name, model in models.items():
            try:
                prediction = model.predict(fixture)
                check(len(prediction) == 1, f"{name}: future-fixture prediction smoke test")
                print(f"  {name} output: {prediction[0]}")
            except Exception as exc:
                check(False, f"{name}: future-fixture prediction failed: {type(exc).__name__}: {exc}")
    else:
        check(False, "Could not identify two distinct teams for smoke test")
else:
    print(f"[SKIP] Feature builder not found in Drive: {FEATURE_BUILDER_FILE}")
    print("[INFO] Dataset, registry and saved-model checks will continue.")

print("\n6. FINAL SAFETY")
print("This script did not call fit(), fit_transform(), or retrain any model.")
print("This script did not write or modify project files.")
print("Review every FAIL/WARNING before proceeding to notebook cleanup.")
print("=" * 78)
