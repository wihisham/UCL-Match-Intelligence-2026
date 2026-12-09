import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import date

from utils.data_loader import load_canonical_data

APP_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = APP_DIR / "data"
FIXTURE_FILE = DATA_DIR / "ucl_2026_27_league_phase_fixtures.csv"

st.set_page_config(
    page_title="UCL Match Explorer | UCL Intelligence",
    page_icon="⚽",
    layout="wide"
)

st.title("⚽ UCL Match Explorer")
st.caption("Preloaded 2026/27 fixtures + manual match selection · Historical team intelligence")

@st.cache_data
def load_history():
    df = load_canonical_data()
    df["match_date"] = pd.to_datetime(df["match_date"], errors="coerce")
    df["reg_home_goals"] = pd.to_numeric(df["reg_home_goals"], errors="coerce")
    df["reg_away_goals"] = pd.to_numeric(df["reg_away_goals"], errors="coerce")
    return df.dropna(subset=[
        "match_date", "reg_home_goals", "reg_away_goals",
        "home_team_canonical", "away_team_canonical"
    ]).copy()

@st.cache_data
def load_fixtures():
    if not FIXTURE_FILE.exists():
        return pd.DataFrame()
    fixtures = pd.read_csv(FIXTURE_FILE)
    required = ["fixture_id", "matchday", "match_date", "home_team", "away_team", "status"]
    missing = [c for c in required if c not in fixtures.columns]
    if missing:
        raise ValueError(f"Fixture file is missing columns: {missing}")
    fixtures["match_date"] = pd.to_datetime(fixtures["match_date"], errors="coerce")
    return fixtures.dropna(subset=["match_date"]).sort_values(
        ["match_date", "matchday", "home_team"]
    ).reset_index(drop=True)

try:
    history = load_history()
    fixtures = load_fixtures()
except Exception as exc:
    st.error(f"Could not load match data: {exc}")
    st.stop()

historical_teams = set(history["home_team_canonical"].dropna()) | set(
    history["away_team_canonical"].dropna()
)
fixture_teams = set()
if not fixtures.empty:
    fixture_teams = set(fixtures["home_team"].dropna()) | set(fixtures["away_team"].dropna())
teams = sorted(historical_teams | fixture_teams)
seasons = sorted(history["season"].dropna().astype(str).unique().tolist())
season_options = sorted(set(seasons + ["2026-27"]))

def team_summary(team, cutoff):
    matches = history[
        (history["match_date"] < pd.Timestamp(cutoff))
        & (
            (history["home_team_canonical"] == team)
            | (history["away_team_canonical"] == team)
        )
    ].copy()
    is_home = matches["home_team_canonical"].eq(team)
    matches["gf"] = matches["reg_home_goals"].where(is_home, matches["reg_away_goals"])
    matches["ga"] = matches["reg_away_goals"].where(is_home, matches["reg_home_goals"])
    matches["outcome"] = "D"
    matches.loc[matches["gf"] > matches["ga"], "outcome"] = "W"
    matches.loc[matches["gf"] < matches["ga"], "outcome"] = "L"
    wins = int((matches["outcome"] == "W").sum())
    draws = int((matches["outcome"] == "D").sum())
    losses = int((matches["outcome"] == "L").sum())
    return {
        "Played": len(matches),
        "Wins": wins,
        "Draws": draws,
        "Losses": losses,
        "Points": wins * 3 + draws,
        "Goals for": int(matches["gf"].sum()),
        "Goals against": int(matches["ga"].sum()),
        "Goal difference": int(matches["gf"].sum() - matches["ga"].sum()),
        "recent": matches.sort_values("match_date").tail(5),
    }

def show_team_card(team, cutoff, column):
    stats = team_summary(team, cutoff)
    with column:
        st.subheader(team)
        st.caption(f"Historical UCL record before {pd.Timestamp(cutoff).date()}")
        a, b, c = st.columns(3)
        a.metric("Played", stats["Played"])
        b.metric("Wins", stats["Wins"])
        c.metric("Points", stats["Points"])
        d, e, f = st.columns(3)
        d.metric("Draws", stats["Draws"])
        e.metric("Losses", stats["Losses"])
        f.metric("Goal difference", f'{stats["Goal difference"]:+d}')
        g, h = st.columns(2)
        g.metric("Goals for", stats["Goals for"])
        h.metric("Goals against", stats["Goals against"])
        recent = stats["recent"]
        st.caption("Last five available UCL matches (chronological order)")
        if recent.empty:
            st.info("No prior UCL matches in the canonical historical dataset.")
        else:
            view = recent[[
                "match_date", "home_team_canonical", "away_team_canonical",
                "reg_home_goals", "reg_away_goals"
            ]].copy()
            view["match_date"] = view["match_date"].dt.strftime("%Y-%m-%d")
            st.dataframe(view, use_container_width=True, hide_index=True)

st.subheader("Choose how to select a match")
mode = st.radio(
    "Match selection mode",
    ["2026/27 Season Fixtures", "Manual Input"],
    horizontal=True
)

if mode == "2026/27 Season Fixtures":
    if fixtures.empty:
        st.warning("The 2026/27 fixture file is unavailable.")
        st.stop()
    st.caption("Choose a matchday and a preloaded fixture. No team names or date entry is needed.")
    matchdays = sorted(fixtures["matchday"].dropna().astype(int).unique().tolist())
    selected_matchday = st.selectbox("Matchday", matchdays)
    day_fixtures = fixtures[fixtures["matchday"].astype(int) == selected_matchday].copy()
    selected_id = st.selectbox(
        "Fixture",
        day_fixtures["fixture_id"].tolist(),
        format_func=lambda fixture_id: (
            lambda row: f'{row["match_date"]:%d %b %Y} · {row["home_team"]} vs {row["away_team"]} · {str(row["status"]).title()}'
        )(day_fixtures.loc[day_fixtures["fixture_id"] == fixture_id].iloc[0])
    )
    selected = day_fixtures.loc[day_fixtures["fixture_id"] == selected_id].iloc[0]
    home_team = str(selected["home_team"])
    away_team = str(selected["away_team"])
    match_date = selected["match_date"].date()
    st.info(
        "Fixture metadata is loaded from the repository snapshot. The 2026/27 results in that file "
        "are not merged into historical statistics until every result has been independently verified."
    )
    st.write(f"**Selected match:** {home_team} vs {away_team}")
    st.write(f"**Date:** {match_date} · **Status in snapshot:** {selected['status']}")
else:
    st.caption("Select a season, teams and match date manually.")
    c1, c2 = st.columns(2)
    with c1:
        selected_season = st.selectbox(
            "Season",
            season_options,
            index=season_options.index("2026-27") if "2026-27" in season_options else 0
        )
        home_team = st.selectbox("Home team", teams, key="manual_home_team")
    with c2:
        away_options = [team for team in teams if team != home_team]
        away_team = st.selectbox("Away team", away_options, key="manual_away_team")
        season_start_year = int(selected_season[:4])
        default_date = date(season_start_year, 9, 1)
        match_date = st.date_input("Match date", value=default_date)

    if home_team == away_team:
        st.error("Home team and away team must be different.")
        st.stop()
    if not (date(season_start_year, 7, 1) <= match_date <= date(season_start_year + 1, 6, 30)):
        st.warning("The selected date falls outside the selected July–June UCL season window.")

st.divider()
st.subheader("Historical team comparison")
st.caption(
    "These are descriptive historical statistics from the canonical 2010/11–2025/26 dataset. "
    "They are not future-match predictions."
)
left, right = st.columns(2)
show_team_card(home_team, match_date, left)
show_team_card(away_team, match_date, right)

st.divider()
st.subheader("Head-to-head history")
h2h = history[
    (history["match_date"] < pd.Timestamp(match_date))
    & (
        ((history["home_team_canonical"] == home_team) & (history["away_team_canonical"] == away_team))
        | ((history["home_team_canonical"] == away_team) & (history["away_team_canonical"] == home_team))
    )
].sort_values("match_date", ascending=False).copy()
st.metric("Previous meetings in canonical dataset", len(h2h))
if h2h.empty:
    st.info("No previous meetings found before the selected match date.")
else:
    h2h_view = h2h[[
        "match_date", "season", "home_team_canonical", "away_team_canonical",
        "reg_home_goals", "reg_away_goals", "stage"
    ]].copy()
    h2h_view["match_date"] = h2h_view["match_date"].dt.strftime("%Y-%m-%d")
    st.dataframe(h2h_view, use_container_width=True, hide_index=True)

st.divider()
st.caption(
    "Data boundary: historical statistics use only canonical completed matches dated before the selected match. "
    "The 2026/27 fixture snapshot is provisional metadata and is not treated as a verified results feed."
)
