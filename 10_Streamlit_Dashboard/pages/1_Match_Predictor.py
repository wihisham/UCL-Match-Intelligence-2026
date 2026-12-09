import streamlit as st
import pandas as pd
import joblib
import numpy as np
from pathlib import Path

from utils.data_loader import load_canonical_data
from utils.feature_builder import build_fixture_features

APP_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = APP_DIR / "models"
DATA_DIR = APP_DIR / "data"
FIXTURE_FILE = DATA_DIR / "ucl_2026_27_league_phase_fixtures.csv"
SEASON_START = pd.Timestamp("2026-07-07")

MODEL_FILES = {
    "match_result": "match_result_logistic_regression_c10.joblib",
    "home_goals": "home_goals_poisson_regression.joblib",
    "away_goals": "away_goals_poisson_regression.joblib",
    "total_goals": "total_goals_dummy_mean.joblib",
}

st.set_page_config(
    page_title="2026/27 Fixture Predictor | UCL Intelligence",
    page_icon="⚽",
    layout="wide"
)

st.title("⚽ UCL 2026/27 Season Fixture Predictor")
st.caption("Preloaded UEFA league-phase fixtures · Saved research models · No manual team/date entry")

@st.cache_data
def load_history():
    return load_canonical_data()

@st.cache_data
def load_fixtures():
    if not FIXTURE_FILE.exists():
        raise FileNotFoundError("The 2026/27 league-phase fixture file is missing.")
    fixtures = pd.read_csv(FIXTURE_FILE)
    required = [
        "fixture_id", "matchday", "match_date", "home_team", "away_team",
        "home_team_id", "away_team_id", "status"
    ]
    missing = [c for c in required if c not in fixtures.columns]
    if missing:
        raise ValueError(f"Fixture file is missing columns: {missing}")
    fixtures["match_date"] = pd.to_datetime(fixtures["match_date"], errors="coerce")
    if fixtures["fixture_id"].duplicated().any():
        raise ValueError("Duplicate fixture IDs detected.")
    if fixtures[["home_team_id", "away_team_id"]].isna().any().any():
        raise ValueError("A fixture is missing a canonical team ID.")
    return fixtures.sort_values(["match_date", "matchday", "home_team"]).reset_index(drop=True)

@st.cache_resource
def load_models():
    loaded = {}
    for name, filename in MODEL_FILES.items():
        path = MODEL_DIR / filename
        if not path.exists():
            raise FileNotFoundError(f"Saved model not found: {path.name}")
        loaded[name] = joblib.load(path)
    return loaded

try:
    historical = load_history()
    fixtures = load_fixtures()
    models = load_models()
except Exception as exc:
    st.error(f"Could not load historical data, fixtures or saved models: {exc}")
    st.stop()

result_model = models["match_result"]
feature_names = getattr(result_model, "feature_names_in_", None)
if feature_names is None:
    st.error("The saved result model does not expose its 48-feature schema.")
    st.stop()
feature_names = list(feature_names)

for model_name, model in models.items():
    schema = getattr(model, "feature_names_in_", None)
    if schema is not None and list(schema) != feature_names:
        st.error(f"Feature schema mismatch detected in {model_name}.")
        st.stop()

# Convert verified 2026/27 results into temporary history rows.
# The canonical historical dataset is left untouched.
played = fixtures[fixtures["status"].eq("played")].copy()
played["reg_home_goals"] = pd.to_numeric(played["reg_home_goals"], errors="coerce")
played["reg_away_goals"] = pd.to_numeric(played["reg_away_goals"], errors="coerce")
played = played.dropna(subset=["reg_home_goals", "reg_away_goals"])

current_season_history = pd.DataFrame({
    "canonical_match_id": played["fixture_id"],
    "season": "2026-27",
    "match_date": played["match_date"],
    "home_team_id": played["home_team_id"].astype(str),
    "away_team_id": played["away_team_id"].astype(str),
    "home_team_canonical": played["home_team"],
    "away_team_canonical": played["away_team"],
    "reg_home_goals": played["reg_home_goals"],
    "reg_away_goals": played["reg_away_goals"],
})
model_history = pd.concat([historical, current_season_history], ignore_index=True, sort=False)

scheduled = fixtures[fixtures["status"].eq("scheduled")].copy()
if scheduled.empty:
    st.success("No scheduled league-phase fixtures remain in the current fixture snapshot.")
    st.stop()

team_count = len(set(fixtures["home_team_id"].astype(str)) | set(fixtures["away_team_id"].astype(str)))
c1, c2, c3, c4 = st.columns(4)
c1.metric("League-phase fixtures", f"{len(fixtures)}")
c2.metric("Results in current-season form", f"{len(played)}")
c3.metric("Scheduled fixtures", f"{len(scheduled)}")
c4.metric("Participating teams", f"{team_count}")

st.info(
    "Fixture snapshot checked 9 December 2026 against UEFA's published league-phase schedule. "
    "The 99 completed results are included in pre-match form; each fixture's own result and all later matches are excluded. "
    "The historical training dataset and saved model files are not modified."
)

def fixture_label(row):
    return (
        f"MD{int(row.matchday)} · {row.match_date:%d %b %Y} · "
        f"{row.home_team} vs {row.away_team}"
    )

def predict_one(row):
    X = build_fixture_features(
        canonical=model_history,
        home_team_id=str(row.home_team_id),
        away_team_id=str(row.away_team_id),
        kickoff_date=row.match_date,
        season_start_date=SEASON_START,
        feature_names=feature_names,
    )
    if X.isna().any().any():
        missing = X.columns[X.isna().any()].tolist()
        raise ValueError(f"Prediction features contain missing values: {missing}")

    probabilities = models["match_result"].predict_proba(X)[0]
    classes = models["match_result"].classes_
    probability_map = {
        str(label): float(value)
        for label, value in zip(classes, probabilities)
    }
    if not np.isfinite(probabilities).all() or not np.isclose(probabilities.sum(), 1.0, atol=1e-6):
        raise ValueError("The match-result model returned invalid probabilities.")

    home_goals = float(models["home_goals"].predict(X)[0])
    away_goals = float(models["away_goals"].predict(X)[0])
    total_baseline = float(models["total_goals"].predict(X)[0])
    if not np.isfinite([home_goals, away_goals, total_baseline]).all():
        raise ValueError("A goal model returned a non-finite value.")

    return {
        "fixture_id": row.fixture_id,
        "date": row.match_date.strftime("%Y-%m-%d"),
        "matchday": int(row.matchday),
        "home_team": row.home_team,
        "away_team": row.away_team,
        "predicted_result": str(models["match_result"].predict(X)[0]),
        "home_win_probability_pct": round(100 * probability_map.get("Home Win", 0.0), 2),
        "draw_probability_pct": round(100 * probability_map.get("Draw", 0.0), 2),
        "away_win_probability_pct": round(100 * probability_map.get("Away Win", 0.0), 2),
        "expected_home_goals": round(max(0.0, home_goals), 2),
        "expected_away_goals": round(max(0.0, away_goals), 2),
        "total_goals_dummy_baseline": round(max(0.0, total_baseline), 2),
        "home_prior_ucl_matches": int(X.iloc[0]["home_team_matches"]),
        "away_prior_ucl_matches": int(X.iloc[0]["away_team_matches"]),
    }

st.subheader("Select a preloaded fixture")
selected_id = st.selectbox(
    "2026/27 scheduled fixtures",
    scheduled["fixture_id"].tolist(),
    format_func=lambda fixture_id: fixture_label(
        scheduled.loc[scheduled["fixture_id"].eq(fixture_id)].iloc[0]
    ),
)
selected = scheduled.loc[scheduled["fixture_id"].eq(selected_id)].iloc[0]

if st.button("Predict selected match", type="primary", use_container_width=True):
    try:
        result = predict_one(selected)
        st.divider()
        st.subheader(f"{result['home_team']} vs {result['away_team']}")
        st.caption(f"Matchday {result['matchday']} · {result['date']}")
        a, b, c = st.columns(3)
        a.metric("Predicted result", result["predicted_result"])
        b.metric(f"{result['home_team']} expected goals", f"{result['expected_home_goals']:.2f}")
        c.metric(f"{result['away_team']} expected goals", f"{result['expected_away_goals']:.2f}")

        st.subheader("Outcome probabilities")
        probability_df = pd.DataFrame([
            {"Outcome": "Home Win", "Probability (%)": result["home_win_probability_pct"]},
            {"Outcome": "Draw", "Probability (%)": result["draw_probability_pct"]},
            {"Outcome": "Away Win", "Probability (%)": result["away_win_probability_pct"]},
        ])
        st.bar_chart(probability_df.set_index("Outcome")["Probability (%)"])
        st.dataframe(probability_df, use_container_width=True, hide_index=True)
        st.metric("Total-goals baseline (Dummy Mean)", f"{result['total_goals_dummy_baseline']:.2f}")
        st.caption(
            "The total-goals estimator is a constant Dummy Mean baseline, not a learned match-specific forecast."
        )
        st.info(
            f"Prior UCL matches used: {result['home_team']} = {result['home_prior_ucl_matches']}; "
            f"{result['away_team']} = {result['away_prior_ucl_matches']}. "
            "Only matches dated before this fixture were used."
        )
    except Exception as exc:
        st.error(f"Prediction could not be generated: {exc}")

st.divider()
st.subheader("Predict all scheduled league-phase fixtures")
st.write(
    "Generate one table for every scheduled fixture in the loaded 2026/27 league-phase list. "
    "No team names or dates need to be entered manually."
)
if st.button("Run predictions for all scheduled matches", use_container_width=True):
    try:
        rows = [predict_one(row) for row in scheduled.itertuples(index=False)]
        batch = pd.DataFrame(rows).sort_values(["date", "matchday", "home_team"])
        st.session_state["ucl_2026_27_batch_predictions"] = batch
        st.success(f"Generated {len(batch)} fixture predictions.")
    except Exception as exc:
        st.error(f"Batch prediction stopped: {exc}")

if "ucl_2026_27_batch_predictions" in st.session_state:
    batch = st.session_state["ucl_2026_27_batch_predictions"]
    st.dataframe(batch, use_container_width=True, hide_index=True)
    st.download_button(
        "Download all fixture predictions (CSV)",
        data=batch.to_csv(index=False).encode("utf-8"),
        file_name="ucl_2026_27_fixture_predictions.csv",
        mime="text/csv",
        use_container_width=True,
    )

st.divider()
st.caption(
    "Scope: 2026/27 league phase (144 fixtures). Knockout-stage pairings are not included because they depend on the league-phase standings and subsequent draws. "
    "Fixture/results snapshot: UEFA, checked 9 December 2026. Qualifying rounds are outside this preloaded league-phase list."
)
st.warning(
    "Research-use limitation: these saved models were evaluated on historical data and are not validated as a live 2026/27 forecasting system. "
    "Domestic-league form, injuries, lineups, transfers and live match information are not included. "
    "The current-season results are used only as pre-match historical form, never as the target fixture's input."
)
st.caption(
    "Saved artifacts: Logistic Regression (match result), Poisson Regression (home/away goals), "
    "Dummy Mean baseline (total goals). No retraining or model-file modification occurs."
)
