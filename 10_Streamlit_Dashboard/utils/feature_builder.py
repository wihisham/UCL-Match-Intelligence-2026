from __future__ import annotations

import pandas as pd
import numpy as np


def _team_history(df: pd.DataFrame, team_id: str, cutoff: pd.Timestamp) -> pd.DataFrame:
    home = df[
        (df["home_team_id"].astype(str) == str(team_id))
        & (pd.to_datetime(df["match_date"], errors="coerce") < cutoff)
    ].copy()
    away = df[
        (df["away_team_id"].astype(str) == str(team_id))
        & (pd.to_datetime(df["match_date"], errors="coerce") < cutoff)
    ].copy()

    home = home.assign(
        goals_for=pd.to_numeric(home["reg_home_goals"], errors="coerce"),
        goals_against=pd.to_numeric(home["reg_away_goals"], errors="coerce"),
    )
    away = away.assign(
        goals_for=pd.to_numeric(away["reg_away_goals"], errors="coerce"),
        goals_against=pd.to_numeric(away["reg_home_goals"], errors="coerce"),
    )

    history = pd.concat([home, away], ignore_index=True)
    history = history.dropna(subset=["match_date", "goals_for", "goals_against"])
    history["match_date"] = pd.to_datetime(history["match_date"], errors="coerce")
    history = history.sort_values(["match_date", "canonical_match_id"], kind="stable")
    history["points"] = np.select(
        [history["goals_for"] > history["goals_against"],
         history["goals_for"] == history["goals_against"]],
        [3, 1], default=0
    )
    history["wins"] = (history["goals_for"] > history["goals_against"]).astype(int)
    history["draws"] = (history["goals_for"] == history["goals_against"]).astype(int)
    history["losses"] = (history["goals_for"] < history["goals_against"]).astype(int)
    history["goal_difference"] = history["goals_for"] - history["goals_against"]
    return history


def _summarize(history: pd.DataFrame, prefix: str) -> dict:
    result = {f"{prefix}_matches": int(len(history))}
    recent = history.tail(5)
    result[f"{prefix}_last5_matches"] = int(len(recent))

    metrics = ("points", "wins", "draws", "losses",
               "goals_for", "goals_against", "goal_difference")
    for metric in metrics:
        # A team/venue with no prior UCL record receives zero-history features,
        # not NaN. This is explicit absence of prior competition data.
        result[f"{prefix}_last5_{metric}"] = (
            float(recent[metric].sum()) if len(recent) else 0.0
        )

    result[f"{prefix}_cumulative_points"] = float(history["points"].sum())
    result[f"{prefix}_cumulative_goal_difference"] = float(
        history["goal_difference"].sum()
    )
    return result


def _ucl_season_year(value: pd.Timestamp) -> int:
    """Return the starting year for a July-to-June UCL season."""
    return value.year if value.month >= 7 else value.year - 1


def build_fixture_features(
    canonical: pd.DataFrame,
    home_team_id: str,
    away_team_id: str,
    kickoff_date,
    season_start_date,
    feature_names: list[str],
) -> pd.DataFrame:
    """Build strictly pre-kickoff UCL features using available historical results."""
    kickoff = pd.Timestamp(kickoff_date).normalize()
    season_start = pd.Timestamp(season_start_date).normalize()

    if kickoff <= season_start:
        raise ValueError("Kickoff date must be after the season start anchor date.")
    if _ucl_season_year(kickoff) != _ucl_season_year(season_start):
        raise ValueError(
            "Season anchor and fixture date must belong to the same UCL season."
        )
    if str(home_team_id) == str(away_team_id):
        raise ValueError("Home and away teams must be different.")

    df = canonical.copy()
    required = [
        "canonical_match_id", "match_date", "home_team_id", "away_team_id",
        "reg_home_goals", "reg_away_goals"
    ]
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError(f"Canonical dataset is missing columns: {missing}")

    df["match_date"] = pd.to_datetime(df["match_date"], errors="coerce")
    df = df.dropna(subset=["match_date"])
    # Strictly exclude the selected fixture and every later match.
    df = df[df["match_date"] < kickoff].copy()

    home_history = _team_history(df, home_team_id, kickoff)
    away_history = _team_history(df, away_team_id, kickoff)

    home_at_home = home_history[
        home_history["home_team_id"].astype(str) == str(home_team_id)
    ]
    away_away = away_history[
        away_history["away_team_id"].astype(str) == str(away_team_id)
    ]

    season_year = _ucl_season_year(kickoff)
    season_label = f"{season_year}-{str(season_year + 1)[-2:]}"

    features = {
        "season_numeric": int(season_year),
        "season_elapsed_days": int((kickoff - season_start).days),
        "format_covid_affected": int(season_label == "2019-20"),
        "format_new_league_phase": int(season_year >= 2024),
    }
    features.update(_summarize(home_history, "home_team"))
    features.update(_summarize(home_at_home, "home_team_home_venue"))
    features.update(_summarize(away_history, "away_team"))
    features.update(_summarize(away_away, "away_team_away_venue"))

    absent = [name for name in feature_names if name not in features]
    if absent:
        raise ValueError(f"Feature builder does not cover model schema: {absent}")

    row = pd.DataFrame([[features[name] for name in feature_names]],
                       columns=feature_names)
    return row
