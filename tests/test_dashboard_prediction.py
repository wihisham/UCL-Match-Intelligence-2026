from pathlib import Path
import sys

DASHBOARD_DIR = Path(__file__).resolve().parents[1] / "10_Streamlit_Dashboard"
sys.path.insert(0, str(DASHBOARD_DIR))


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


def test_historical_match_predictor_renders_without_upcoming_fixture_mode():
    from streamlit.testing.v1 import AppTest

    page = DASHBOARD_DIR / "pages" / "1_Match_Predictor.py"
    app = AppTest.from_file(str(page), default_timeout=30).run()
    assert len(app.exception) == 0
    labels = [str(item.label) for item in app.selectbox]
    assert "Historical season" in labels
    assert "Home team" in labels
    assert "Away team" in labels
    assert any("Historical match date" in str(item.label) for item in app.date_input)
    assert any("Run historical model prediction" in str(item.label) for item in app.button)
    assert not any("2026/27 Season Fixtures" in str(item) for item in app.radio)


def test_feature_builder_excludes_selected_and_later_matches():
    import pandas as pd
    from utils.feature_builder import build_fixture_features

    data = pd.DataFrame([
        {
            "canonical_match_id": "a", "match_date": "2024-09-10",
            "home_team_id": "team_a", "away_team_id": "team_b",
            "reg_home_goals": 2, "reg_away_goals": 0,
        },
        {
            "canonical_match_id": "b", "match_date": "2024-10-01",
            "home_team_id": "team_a", "away_team_id": "team_c",
            "reg_home_goals": 5, "reg_away_goals": 0,
        },
    ])
    features = build_fixture_features(
        canonical=data,
        home_team_id="team_a",
        away_team_id="team_b",
        kickoff_date="2024-10-01",
        season_start_date="2024-09-10",
        feature_names=[
            "season_numeric", "season_elapsed_days",
            "format_covid_affected", "format_new_league_phase",
            "home_team_matches", "home_team_last5_matches",
            "home_team_last5_points", "home_team_last5_wins",
            "home_team_last5_draws", "home_team_last5_losses",
            "home_team_last5_goals_for", "home_team_last5_goals_against",
            "home_team_last5_goal_difference",
            "home_team_cumulative_points",
            "home_team_cumulative_goal_difference",
            "home_team_home_venue_matches",
            "home_team_home_venue_last5_matches",
            "home_team_home_venue_last5_points",
            "home_team_home_venue_last5_wins",
            "home_team_home_venue_last5_draws",
            "home_team_home_venue_last5_losses",
            "home_team_home_venue_last5_goals_for",
            "home_team_home_venue_last5_goals_against",
            "home_team_home_venue_last5_goal_difference",
            "home_team_home_venue_cumulative_points",
            "home_team_home_venue_cumulative_goal_difference",
            "away_team_matches", "away_team_last5_matches",
            "away_team_last5_points", "away_team_last5_wins",
            "away_team_last5_draws", "away_team_last5_losses",
            "away_team_last5_goals_for", "away_team_last5_goals_against",
            "away_team_last5_goal_difference",
            "away_team_cumulative_points",
            "away_team_cumulative_goal_difference",
            "away_team_away_venue_matches",
            "away_team_away_venue_last5_matches",
            "away_team_away_venue_last5_points",
            "away_team_away_venue_last5_wins",
            "away_team_away_venue_last5_draws",
            "away_team_away_venue_last5_losses",
            "away_team_away_venue_last5_goals_for",
            "away_team_away_venue_last5_goals_against",
            "away_team_away_venue_last5_goal_difference",
            "away_team_away_venue_cumulative_points",
            "away_team_away_venue_cumulative_goal_difference",
        ],
    )
    assert features.loc[0, "home_team_matches"] == 1


def test_historical_predictor_runs_and_displays_three_outcome_percentages():
    from streamlit.testing.v1 import AppTest

    page = DASHBOARD_DIR / "pages" / "1_Match_Predictor.py"
    app = AppTest.from_file(str(page), default_timeout=45).run()
    assert len(app.exception) == 0

    run_button = next(
        item for item in app.button
        if item.label == "Run historical model prediction"
    )
    run_button.click().run()
    assert len(app.exception) == 0

    metrics = {item.label: item.value for item in app.metric}
    expected = {
        "Home win", "Draw", "Away win",
        "Home goals estimate", "Away goals estimate",
        "Total-goals baseline (mean)",
    }
    assert expected.issubset(metrics), f"Missing prediction metrics: {metrics}"

    percentages = [
        float(str(metrics[label]).replace("%", "").strip())
        for label in ("Home win", "Draw", "Away win")
    ]
    assert all(0.0 <= value <= 100.0 for value in percentages)
    assert abs(sum(percentages) - 100.0) <= 0.2

    goal_values = [
        float(str(metrics[label]).replace(",", ""))
        for label in (
            "Home goals estimate", "Away goals estimate",
            "Total-goals baseline (mean)",
        )
    ]
    assert all(value >= 0.0 and value < float("inf") for value in goal_values)
