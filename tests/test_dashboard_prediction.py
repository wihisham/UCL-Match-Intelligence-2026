from pathlib import Path
import sys

import pandas as pd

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


def test_match_explorer_fixture_mode_renders():
    from streamlit.testing.v1 import AppTest

    page = DASHBOARD_DIR / "pages" / "1_Match_Predictor.py"
    app = AppTest.from_file(str(page), default_timeout=30).run()
    assert len(app.exception) == 0, "Fixture mode failed to render."
    assert any("2026/27 Season Fixtures" in str(item) for item in app.radio)
    assert len(app.selectbox) >= 2


def test_match_explorer_manual_mode_renders():
    from streamlit.testing.v1 import AppTest

    page = DASHBOARD_DIR / "pages" / "1_Match_Predictor.py"
    app = AppTest.from_file(str(page), default_timeout=30).run()
    app.radio[0].set_value("Manual Input")
    app.run()
    assert len(app.exception) == 0, "Manual input mode failed to render."
    labels = [str(item.label) for item in app.selectbox]
    assert "Season" in labels
    assert "Home team" in labels
    assert "Away team" in labels
    assert any("Match date" in str(item.label) for item in app.date_input)


def test_fixture_snapshot_has_unique_ids_and_valid_team_pairs():
    fixture_file = DASHBOARD_DIR / "data" / "ucl_2026_27_league_phase_fixtures.csv"
    fixtures = pd.read_csv(fixture_file)
    assert fixtures["fixture_id"].is_unique
    assert fixtures["home_team"].notna().all()
    assert fixtures["away_team"].notna().all()
    assert (fixtures["home_team"] != fixtures["away_team"]).all()
    assert pd.to_datetime(fixtures["match_date"], errors="coerce").notna().all()
