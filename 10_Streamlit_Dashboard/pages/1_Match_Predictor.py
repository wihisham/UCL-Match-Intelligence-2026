import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import date

from utils.data_loader import load_canonical_data
from utils.feature_builder import build_fixture_features
from utils.model_loader import get_feature_schema, load_models

APP_DIR = Path(__file__).resolve().parent.parent

st.set_page_config(
    page_title="UCL Match Predictor | UCL Intelligence",
    page_icon="⚽",
    layout="wide"
)

st.title("⚽ UCL Match Predictor")
st.caption("Manual historical match testing · Saved research models · No 2026/27 fixture feed")

@st.cache_data
def load_history():
    df = load_canonical_data()
    df["match_date"] = pd.to_datetime(df["match_date"], errors="coerce")
    df["reg_home_goals"] = pd.to_numeric(df["reg_home_goals"], errors="coerce")
    df["reg_away_goals"] = pd.to_numeric(df["reg_away_goals"], errors="coerce")
    return df.dropna(subset=[
        "match_date", "reg_home_goals", "reg_away_goals",
        "home_team_canonical", "away_team_canonical",
        "home_team_id", "away_team_id", "season"
    ]).copy()

try:
    history = load_history()
    models = load_models()
    result_features = get_feature_schema("match_result")
except Exception as exc:
    st.error(f"Could not load historical data or saved models: {exc}")
    st.stop()

# The interface is deliberately restricted to dates before today. This page is
# a historical model/backtesting demonstration, not an upcoming-match service.
today = date.today()
history = history[history["match_date"].dt.date < today].copy()
seasons = sorted(history["season"].astype(str).unique().tolist())
if not seasons:
    st.error("No completed historical matches are available.")
    st.stop()

st.info(
    "Historical research mode: choose a past UCL season, teams and match date. "
    "The model uses only canonical results dated before the selected date. "
    "2026/27 upcoming fixtures are not loaded here."
)

default_season = "2025-26" if "2025-26" in seasons else seasons[-1]
selected_season = st.selectbox(
    "Historical season",
    seasons,
    index=seasons.index(default_season)
)
season_df = history[history["season"].astype(str) == selected_season].copy()
season_start = season_df["match_date"].min().normalize()
season_end = season_df["match_date"].max().normalize()

teams = sorted(
    set(season_df["home_team_canonical"].dropna())
    | set(season_df["away_team_canonical"].dropna())
)
if len(teams) < 2:
    st.error("The selected season does not contain enough teams.")
    st.stop()

left, right = st.columns(2)
with left:
    home_team = st.selectbox("Home team", teams, key="historical_home")
with right:
    away_options = [team for team in teams if team != home_team]
    away_team = st.selectbox("Away team", away_options, key="historical_away")

default_match_date = min(
    max(season_start.date() + pd.Timedelta(days=1), date(season_start.year, 10, 1)),
    min(season_end.date(), today - pd.Timedelta(days=1))
)
match_date = st.date_input(
    "Historical match date",
    value=default_match_date,
    min_value=season_start.date() + pd.Timedelta(days=1),
    max_value=min(season_end.date(), today - pd.Timedelta(days=1))
)

if not (season_start.date() < match_date <= season_end.date()):
    st.error("Choose a date inside the selected historical season, after its first match date.")
    st.stop()
if match_date >= today:
    st.error("Only past match dates are supported in this historical research interface.")
    st.stop()

st.caption(
    f"Selected: **{home_team} vs {away_team}** · {match_date} · Season {selected_season}"
)

if st.button("Run historical model prediction", type="primary"):
    try:
        home_rows = history[
            history["home_team_canonical"].eq(home_team)
        ]
        away_rows = history[
            history["away_team_canonical"].eq(away_team)
        ]
        home_ids = home_rows["home_team_id"].dropna().astype(str).tolist()
        away_ids = away_rows["away_team_id"].dropna().astype(str).tolist()
        if not home_ids or not away_ids:
            raise ValueError("Could not resolve canonical team IDs for this selection.")

        home_team_id = home_ids[0]
        away_team_id = away_ids[0]
        feature_row = build_fixture_features(
            canonical=history,
            home_team_id=home_team_id,
            away_team_id=away_team_id,
            kickoff_date=match_date,
            season_start_date=season_start,
            feature_names=result_features,
        )

        result_model = models["match_result"]
        probabilities = result_model.predict_proba(feature_row)[0]
        raw_classes = [str(label).strip().upper() for label in result_model.classes_]
        class_aliases = {
            "H": "H",
            "HOME": "H",
            "HOME WIN": "H",
            "D": "D",
            "DRAW": "D",
            "A": "A",
            "AWAY": "A",
            "AWAY WIN": "A",
        }
        try:
            classes = [class_aliases[label] for label in raw_classes]
        except KeyError as exc:
            raise ValueError(
                "Unrecognized result-model class label: "
                f"{exc.args[0]}. Expected Home Win, Draw and Away Win."
            ) from exc

        required_classes = {"H", "D", "A"}
        if set(classes) != required_classes or len(classes) != 3:
            raise ValueError(
                "The saved result model must contain one class each for "
                f"Home Win, Draw and Away Win; received: {raw_classes}"
            )

        # Normalize defensively so the displayed three percentages total 100%.
        probability_total = float(sum(probabilities))
        if probability_total <= 0:
            raise ValueError("The result model returned invalid probabilities.")
        probability_map = {
            label: float(probability) / probability_total
            for label, probability in zip(classes, probabilities)
        }
        predicted_class = max(probability_map, key=probability_map.get)

        home_goals = float(models["home_goals"].predict(feature_row)[0])
        away_goals = float(models["away_goals"].predict(feature_row)[0])
        total_goals_baseline = float(models["total_goals"].predict(feature_row)[0])
        predicted_home = max(0, int(round(home_goals)))
        predicted_away = max(0, int(round(away_goals)))

        st.subheader("Historical outcome probabilities")
        st.caption(
            "Percentages are the saved model's class probabilities for this "
            "historical test date; they are not live or upcoming-match forecasts."
        )
        p1, p2, p3 = st.columns(3)
        p1.metric("Home win", f'{probability_map["H"]:.1%}')
        p2.metric("Draw", f'{probability_map["D"]:.1%}')
        p3.metric("Away win", f'{probability_map["A"]:.1%}')
        for label, title in (
            ("H", "Home win"), ("D", "Draw"), ("A", "Away win")
        ):
            st.progress(probability_map[label], text=f"{title}: {probability_map[label]:.1%}")
        st.metric(
            "Model's most likely outcome",
            {"H": "Home Win", "D": "Draw", "A": "Away Win"}[predicted_class]
        )
        g1, g2 = st.columns(2)
        g1.metric("Home goals estimate", f"{home_goals:.2f}")
        g2.metric("Away goals estimate", f"{away_goals:.2f}")
        st.metric("Total-goals baseline (mean)", f"{total_goals_baseline:.2f}")
        st.caption(
            "The total-goals value is a constant Dummy Mean benchmark, not a "
            "fixture-specific learned estimate."
        )
        st.subheader("Rounded score estimate")
        st.title(f"{predicted_home} – {predicted_away}")

        actual = season_df[
            season_df["match_date"].dt.date.eq(match_date)
            & season_df["home_team_canonical"].eq(home_team)
            & season_df["away_team_canonical"].eq(away_team)
        ]
        if not actual.empty:
            row = actual.iloc[0]
            actual_home = int(row["reg_home_goals"])
            actual_away = int(row["reg_away_goals"])
            actual_result = (
                "H" if actual_home > actual_away
                else "A" if actual_home < actual_away
                else "D"
            )
            st.subheader("Historical backtest comparison")
            st.write(f"**Actual score:** {actual_home} – {actual_away}")
            st.write(
                "**Outcome check:** "
                + ("Correct" if str(predicted_class) == actual_result else "Incorrect")
            )
        else:
            st.info(
                "No exact canonical fixture was found for this team pair and date. "
                "The model output is shown as a historical feature-based research test."
            )

        st.caption(
            "Research limitation: these are retrospective model outputs, not live forecasts. "
            "The saved models have known limitations; see the final model evaluation report."
        )
    except Exception as exc:
        st.error(f"Could not run the historical model test: {exc}")

st.divider()
st.subheader("Model evaluation reference")
st.write(
    "Chronological test-set baseline: match-result accuracy 0.5457, macro F1 0.4138, "
    "home-goals MAE 1.2105 and away-goals MAE 1.0334. "
    "These aggregate metrics do not guarantee accuracy for an individual match."
)
