from pathlib import Path
import sys

import numpy as np
import pandas as pd

DASHBOARD_DIR = Path(__file__).resolve().parents[1] / "10_Streamlit_Dashboard"
sys.path.insert(0, str(DASHBOARD_DIR))

from utils.data_loader import load_canonical_data
from utils.feature_builder import build_fixture_features
from utils.model_loader import get_feature_schema, load_models
from utils.prediction_engine import predict_match


def _fixture():
    canonical = load_canonical_data()
    ids = pd.concat(
        [canonical["home_team_id"], canonical["away_team_id"]],
        ignore_index=True,
    ).dropna().astype(str)
    top_ids = ids.value_counts().index.tolist()
    assert len(top_ids) >= 2, "Canonical dataset must contain at least two teams."
    return canonical, top_ids[0], top_ids[1]


def test_all_registered_models_load_with_matching_schema():
    models = load_models()
    assert set(models) == {"match_result", "home_goals", "away_goals", "total_goals"}

    reference = get_feature_schema("match_result")
    assert len(reference) == 48

    for name, model in models.items():
        assert getattr(model, "n_features_in_", None) == 48, name
        names = getattr(model, "feature_names_in_", None)
        assert names is not None, name
        assert list(names) == reference, name


def test_pre_match_feature_builder_and_all_model_predictions():
    canonical, home_id, away_id = _fixture()
    feature_names = get_feature_schema("match_result")

    kickoff = pd.Timestamp("2026-10-01")
    season_start = pd.Timestamp("2026-09-01")
    X = build_fixture_features(
        canonical=canonical,
        home_team_id=home_id,
        away_team_id=away_id,
        kickoff_date=kickoff,
        season_start_date=season_start,
        feature_names=feature_names,
    )

    assert X.shape == (1, 48)
    assert list(X.columns) == feature_names
    assert not X.isna().any().any()
    assert int(X.iloc[0]["season_elapsed_days"]) == 30

    result = predict_match(X)
    assert set(result) == {"match_result", "home_goals", "away_goals", "total_goals"}

    probabilities = result["match_result"]
    assert len(probabilities) == 3
    assert all(np.isfinite(value) and 0 <= value <= 1 for value in probabilities.values())
    assert np.isclose(sum(probabilities.values()), 1.0, atol=1e-6)

    for key in ("home_goals", "away_goals", "total_goals"):
        assert np.isfinite(result[key]), key

    assert result["home_goals"] >= 0
    assert result["away_goals"] >= 0
    assert result["total_goals"] >= 0


def test_feature_builder_rejects_same_team_fixture():
    canonical, home_id, _ = _fixture()
    with np.testing.assert_raises(ValueError):
        build_fixture_features(
            canonical=canonical,
            home_team_id=home_id,
            away_team_id=home_id,
            kickoff_date=pd.Timestamp("2026-10-01"),
            season_start_date=pd.Timestamp("2026-09-01"),
            feature_names=get_feature_schema("match_result"),
        )


def test_feature_builder_rejects_cross_season_anchor():
    canonical, home_id, away_id = _fixture()
    with np.testing.assert_raises_regex(ValueError, "same UCL season"):
        build_fixture_features(
            canonical=canonical,
            home_team_id=home_id,
            away_team_id=away_id,
            kickoff_date=pd.Timestamp("2026-10-01"),
            season_start_date=pd.Timestamp("2025-09-01"),
            feature_names=get_feature_schema("match_result"),
        )


def test_dashboard_modules_render_without_streamlit_exceptions():
    from streamlit.testing.v1 import AppTest

    app_file = DASHBOARD_DIR / "app.py"
    modules = [
        "Overview",
        "Team Intelligence",
        "Player Analytics",
        "Weather & Stadium",
        "Live Match Center",
        "Data Explorer",
    ]

    for module in modules:
        app = AppTest.from_file(str(app_file), default_timeout=30).run()
        assert len(app.exception) == 0, f"Initial dashboard render failed: {module}"

        app.sidebar.radio[0].set_value(module)
        app.run()
        assert len(app.exception) == 0, f"Dashboard module failed to render: {module}"


def test_match_predictor_page_renders_and_executes_prediction():
    from streamlit.testing.v1 import AppTest

    predictor_file = DASHBOARD_DIR / "pages" / "1_Match_Predictor.py"
    app = AppTest.from_file(str(predictor_file), default_timeout=30).run()
    assert len(app.exception) == 0, "Match Predictor initial render failed."

    app.button[0].click()
    app.run()
    assert len(app.exception) == 0, "Match Predictor failed to execute its prediction path."


def test_2026_27_fixture_snapshot_and_pre_match_result_history():
    fixture_file = DASHBOARD_DIR / "data" / "ucl_2026_27_league_phase_fixtures.csv"
    fixtures = pd.read_csv(fixture_file)
    assert len(fixtures) == 144
    assert fixtures["fixture_id"].is_unique
    assert fixtures["home_team_id"].notna().all()
    assert fixtures["away_team_id"].notna().all()
    assert (fixtures["status"] == "played").sum() == 99
    assert (fixtures["status"] == "scheduled").sum() == 45

    historical = load_canonical_data()
    played = fixtures[fixtures["status"] == "played"].copy()
    played["match_date"] = pd.to_datetime(played["match_date"])
    current = pd.DataFrame({
        "canonical_match_id": played["fixture_id"],
        "match_date": played["match_date"],
        "home_team_id": played["home_team_id"].astype(str),
        "away_team_id": played["away_team_id"].astype(str),
        "reg_home_goals": played["reg_home_goals"],
        "reg_away_goals": played["reg_away_goals"],
    })
    combined = pd.concat([historical, current], ignore_index=True, sort=False)

    scheduled = fixtures[fixtures["status"] == "scheduled"].copy()
    scheduled["match_date"] = pd.to_datetime(scheduled["match_date"])
    fixture = scheduled.sort_values("match_date").iloc[0]
    X = build_fixture_features(
        canonical=combined,
        home_team_id=str(fixture["home_team_id"]),
        away_team_id=str(fixture["away_team_id"]),
        kickoff_date=fixture["match_date"],
        season_start_date=pd.Timestamp("2026-07-07"),
        feature_names=get_feature_schema("match_result"),
    )
    assert X.shape == (1, 48)
    assert not X.isna().any().any()
    assert int(X.iloc[0]["season_numeric"]) == 2026

    prediction = predict_match(X)
    assert len(prediction["match_result"]) == 3
    assert np.isclose(sum(prediction["match_result"].values()), 1.0, atol=1e-6)


def test_all_scheduled_2026_27_fixtures_can_be_predicted():
    fixture_file = DASHBOARD_DIR / "data" / "ucl_2026_27_league_phase_fixtures.csv"
    fixtures = pd.read_csv(fixture_file)
    historical = load_canonical_data()
    played = fixtures[fixtures["status"] == "played"].copy()
    played["match_date"] = pd.to_datetime(played["match_date"])
    current = pd.DataFrame({
        "canonical_match_id": played["fixture_id"],
        "match_date": played["match_date"],
        "home_team_id": played["home_team_id"].astype(str),
        "away_team_id": played["away_team_id"].astype(str),
        "reg_home_goals": played["reg_home_goals"],
        "reg_away_goals": played["reg_away_goals"],
    })
    combined = pd.concat([historical, current], ignore_index=True, sort=False)
    scheduled = fixtures[fixtures["status"] == "scheduled"].copy()
    scheduled["match_date"] = pd.to_datetime(scheduled["match_date"])
    models = load_models()
    features = get_feature_schema("match_result")

    outputs = []
    for fixture in scheduled.itertuples(index=False):
        X = build_fixture_features(
            canonical=combined,
            home_team_id=str(fixture.home_team_id),
            away_team_id=str(fixture.away_team_id),
            kickoff_date=fixture.match_date,
            season_start_date=pd.Timestamp("2026-07-07"),
            feature_names=features,
        )
        assert not X.isna().any().any(), fixture.fixture_id
        probs = models["match_result"].predict_proba(X)[0]
        assert np.isfinite(probs).all(), fixture.fixture_id
        assert np.isclose(probs.sum(), 1.0, atol=1e-6), fixture.fixture_id
        outputs.append(float(models["home_goals"].predict(X)[0]))
        outputs.append(float(models["away_goals"].predict(X)[0]))
    assert len(outputs) == 2 * len(scheduled)
    assert np.isfinite(outputs).all()
