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
