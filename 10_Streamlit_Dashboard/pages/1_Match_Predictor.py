import streamlit as st
import pandas as pd
import numpy as np
import joblib
from pathlib import Path

# ------------------------------------------------------------
# PATHS
# ------------------------------------------------------------
APP_DIR = Path(__file__).resolve().parent.parent
ROOT = APP_DIR

DATA_FILE = (
    ROOT / "data" / "ucl_model_dataset_v2.csv"
)

MODEL_DIR = ROOT / "models"

MODEL_FILES = {
    "match_result": "match_result_logistic_regression_c10.joblib",
    "home_goals": "home_goals_poisson_regression.joblib",
    "away_goals": "away_goals_poisson_regression.joblib",
    "total_goals": "total_goals_dummy_mean.joblib"
}

# ------------------------------------------------------------
# PAGE
# ------------------------------------------------------------
st.set_page_config(
    page_title="Match Predictor | UCL Intelligence",
    page_icon="⚽",
    layout="wide"
)

st.title("⚽ Match Predictor")
st.caption(
    "Saved historical ML models | Historical-row demonstration"
)

st.warning(
    "This version evaluates selected historical match records. "
    "It is not yet a future-fixture prediction interface."
)

# ------------------------------------------------------------
# LOAD DATA AND MODELS
# ------------------------------------------------------------
@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE)

@st.cache_resource
def load_models():
    return {
        name: joblib.load(MODEL_DIR / filename)
        for name, filename in MODEL_FILES.items()
    }

try:
    df = load_data()
    models = load_models()
except Exception as e:
    st.error(f"Loading failed: {e}")
    st.stop()

# ------------------------------------------------------------
# FEATURE SCHEMA
# ------------------------------------------------------------
result_model = models["match_result"]
feature_names = getattr(result_model, "feature_names_in_", None)

if feature_names is None:
    st.error("Model feature schema is unavailable.")
    st.stop()

feature_names = list(feature_names)

missing = [c for c in feature_names if c not in df.columns]

if missing:
    st.error(f"Missing model features: {missing}")
    st.stop()

# Ensure all models use the same feature schema
for name, model in models.items():
    model_features = getattr(model, "feature_names_in_", None)
    if model_features is not None:
        if list(model_features) != feature_names:
            st.error(f"Feature schema mismatch: {name}")
            st.stop()

# ------------------------------------------------------------
# MATCH IDENTIFICATION
# ------------------------------------------------------------
candidate_columns = {
    "date": ["date", "match_date", "utc_date"],
    "home": ["home_team", "home", "home_team_name"],
    "away": ["away_team", "away", "away_team_name"],
    "season": ["season"],
    "stage": ["stage", "round", "competition_stage"]
}

def find_column(candidates):
    for col in candidates:
        if col in df.columns:
            return col
    return None

date_col = find_column(candidate_columns["date"])
home_col = find_column(candidate_columns["home"])
away_col = find_column(candidate_columns["away"])
season_col = find_column(candidate_columns["season"])
stage_col = find_column(candidate_columns["stage"])

def match_label(idx):
    row = df.iloc[idx]
    parts = []

    if date_col:
        parts.append(str(row[date_col]))
    if home_col:
        parts.append(str(row[home_col]))
    if away_col:
        parts.append(str(row[away_col]))
    if season_col:
        parts.append(f"({row[season_col]})")

    return " | ".join(parts) if parts else f"Dataset row {idx}"

# Keep rows with complete feature inputs
valid_mask = df[feature_names].notna().all(axis=1)
valid_indices = np.flatnonzero(valid_mask.to_numpy())

if len(valid_indices) == 0:
    st.error("No complete rows available for prediction.")
    st.stop()

labels = {
    int(idx): match_label(int(idx))
    for idx in valid_indices
}

selected_idx = st.selectbox(
    "Select a historical match",
    options=list(labels.keys()),
    format_func=lambda idx: labels[idx]
)

selected_row = df.iloc[[selected_idx]]
X = selected_row[feature_names].copy()

# ------------------------------------------------------------
# PREDICTION
# ------------------------------------------------------------
try:
    result_prediction = models["match_result"].predict(X)[0]
    result_probabilities = models["match_result"].predict_proba(X)[0]

    classes = list(models["match_result"].classes_)
    probability_map = {
        str(label): float(prob)
        for label, prob in zip(classes, result_probabilities)
    }

    home_goals = float(models["home_goals"].predict(X)[0])
    away_goals = float(models["away_goals"].predict(X)[0])
    total_goals = float(models["total_goals"].predict(X)[0])

except Exception as e:
    st.error(f"Prediction failed: {e}")
    st.stop()

# ------------------------------------------------------------
# DISPLAY
# ------------------------------------------------------------
st.divider()
st.subheader("Model Output")

c1, c2, c3 = st.columns(3)

c1.metric("Predicted Result", str(result_prediction))
c2.metric("Expected Home Goals", f"{home_goals:.2f}")
c3.metric("Expected Away Goals", f"{away_goals:.2f}")

st.metric("Expected Total Goals", f"{total_goals:.2f}")

st.subheader("Outcome Probabilities")

prob_df = pd.DataFrame({
    "Outcome": list(probability_map.keys()),
    "Probability": list(probability_map.values())
})

prob_df["Probability (%)"] = (
    prob_df["Probability"] * 100
).round(2)

st.bar_chart(
    prob_df.set_index("Outcome")["Probability (%)"]
)

st.dataframe(
    prob_df[["Outcome", "Probability (%)"]],
    use_container_width=True,
    hide_index=True
)

# ------------------------------------------------------------
# MATCH METADATA
# ------------------------------------------------------------
st.subheader("Selected Match Record")

metadata_cols = [
    c for c in [
        date_col, season_col, stage_col, home_col, away_col
    ] if c is not None
]

if metadata_cols:
    st.dataframe(
        selected_row[metadata_cols],
        use_container_width=True,
        hide_index=True
    )

st.caption(
    "Predictions are generated from saved models and pre-match "
    "features stored in the historical dataset. This demonstration "
    "does not establish future-match predictive performance."
)
