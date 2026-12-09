import streamlit as st
import pandas as pd
from datetime import date, timedelta

from utils.data_loader import load_canonical_data

st.set_page_config(page_title="Upcoming Fixture Intelligence | UCL Intelligence", page_icon="⚽", layout="wide")
st.title("⚽ Upcoming Fixture Intelligence")
st.caption("Choose an upcoming match-up and explore both teams using verified historical UCL evidence.")

@st.cache_data
def load_history():
    df = load_canonical_data()
    df["match_date"] = pd.to_datetime(df["match_date"], errors="coerce")
    for col in ("reg_home_goals", "reg_away_goals"):
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df.dropna(subset=["match_date", "reg_home_goals", "reg_away_goals",
                             "home_team_canonical", "away_team_canonical",
                             "home_team_id", "away_team_id"]).sort_values("match_date").copy()

def team_matches(df, team, cutoff):
    home = df[df["home_team_canonical"].eq(team)].copy()
    home["venue"], home["gf"], home["ga"] = "Home", home["reg_home_goals"], home["reg_away_goals"]
    away = df[df["away_team_canonical"].eq(team)].copy()
    away["venue"], away["gf"], away["ga"] = "Away", away["reg_away_goals"], away["reg_home_goals"]
    matches = pd.concat([home, away], ignore_index=True)
    matches = matches[matches["match_date"] < pd.Timestamp(cutoff)].sort_values("match_date")
    matches["result"] = "D"
    matches.loc[matches["gf"] > matches["ga"], "result"] = "W"
    matches.loc[matches["gf"] < matches["ga"], "result"] = "L"
    matches["points"] = matches["result"].map({"W": 3, "D": 1, "L": 0})
    return matches

def show_team_panel(matches, venue_filter, title):
    st.markdown("**" + title + "**")
    subset = matches[matches["venue"].eq(venue_filter)] if venue_filter else matches
    recent = subset.tail(5)
    wins = int((subset["result"] == "W").sum())
    draws = int((subset["result"] == "D").sum())
    losses = int((subset["result"] == "L").sum())
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Matches", len(subset))
    c2.metric("W / D / L", f"{wins} / {draws} / {losses}")
    c3.metric("Goals for", int(subset["gf"].sum()))
    c4.metric("Goals against", int(subset["ga"].sum()))
    if not subset.empty:
        st.caption(f"Points per match: {subset['points'].mean():.2f} · Goals per match: {subset['gf'].mean():.2f} scored / {subset['ga'].mean():.2f} conceded")
    st.markdown("Recent form (last five available UCL matches)")
    if recent.empty:
        st.info("No prior UCL matches available for this team and venue filter.")
    else:
        st.write("  ·  ".join(recent["result"].tolist()))
        view = recent[["match_date", "home_team_canonical", "away_team_canonical",
                       "reg_home_goals", "reg_away_goals", "result"]].copy()
        view["match_date"] = view["match_date"].dt.strftime("%Y-%m-%d")
        st.dataframe(view.sort_values("match_date", ascending=False), use_container_width=True, hide_index=True)

try:
    history = load_history()
except Exception as exc:
    st.error(f"Could not load the canonical historical dataset: {exc}")
    st.stop()

if history.empty:
    st.error("The canonical dataset contains no completed matches.")
    st.stop()

teams = sorted(set(history["home_team_canonical"].dropna()) | set(history["away_team_canonical"].dropna()))
latest_data_date = history["match_date"].max().date()
today = date.today()
st.info("Enter a future fixture date and select both teams. The analysis uses completed UCL matches before that date. It does not produce a winner call, W/D/L probabilities or score forecast.")
st.caption(f"Historical evidence: {len(history):,} matches · {history['season'].nunique()} seasons · latest dataset match: {latest_data_date}")

c1, c2 = st.columns(2)
with c1:
    home_team = st.selectbox("Home team", teams, key="fixture_home")
with c2:
    away_team = st.selectbox("Away team", [team for team in teams if team != home_team], key="fixture_away")

fixture_date = st.date_input("Upcoming fixture date", value=max(today, latest_data_date + timedelta(days=1)),
                             min_value=today, help="Manual fixture input; no live fixture feed is connected.")

if st.button("Analyse fixture", type="primary"):
    cutoff = pd.Timestamp(fixture_date)
    home_history = team_matches(history, home_team, cutoff)
    away_history = team_matches(history, away_team, cutoff)
    season_year = fixture_date.year if fixture_date.month >= 7 else fixture_date.year - 1
    st.divider()
    st.subheader(f"{home_team} vs {away_team}")
    st.caption(f"Fixture: {fixture_date.isoformat()} · UCL season context: {season_year}/{str(season_year + 1)[-2:]} · Evidence cutoff: before kickoff date")

    left, right = st.columns(2)
    with left:
        st.subheader(home_team)
        show_team_panel(home_history, None, "Overall UCL record")
        show_team_panel(home_history, "Home", "Home-venue record")
    with right:
        st.subheader(away_team)
        show_team_panel(away_history, None, "Overall UCL record")
        show_team_panel(away_history, "Away", "Away-venue record")

    st.divider()
    st.subheader("Head-to-head history")
    h2h = history[(history["match_date"] < cutoff) & (
        (history["home_team_canonical"].eq(home_team) & history["away_team_canonical"].eq(away_team)) |
        (history["home_team_canonical"].eq(away_team) & history["away_team_canonical"].eq(home_team))
    )].sort_values("match_date", ascending=False)
    st.metric("Previous UCL meetings", len(h2h))
    if h2h.empty:
        st.info("No previous meeting found in the available canonical dataset.")
    else:
        view = h2h[["match_date", "season", "home_team_canonical", "away_team_canonical",
                    "reg_home_goals", "reg_away_goals", "stage"]].copy()
        view["match_date"] = view["match_date"].dt.strftime("%Y-%m-%d")
        st.dataframe(view, use_container_width=True, hide_index=True)

    st.subheader("Evidence and limitations")
    st.markdown("- Only completed UCL matches dated before the selected fixture are used.\n- Recent form means the last five available UCL matches, not domestic-league form.\n- Venue records use historical home matches for the selected home team and away matches for the selected away team.\n- Injuries, transfers, confirmed line-ups, tactical changes and live match context are not included.\n- This is historical team intelligence, not a winner prediction or probability forecast.")

st.divider()
st.caption("Research context: the saved historical result model achieved 0.5457 accuracy and 0.4138 macro F1 on its chronological test set; draw F1 was 0.07. These aggregate results do not establish reliable future-match forecasting performance.")
