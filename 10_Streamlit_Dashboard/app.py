import streamlit as st
import pandas as pd
import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = APP_DIR.parent
sys.path.insert(0, str(APP_DIR))

from utils.data_loader import load_canonical_data

st.set_page_config(
    page_title="UCL Match Intelligence 2026",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded"
)

@st.cache_data
def get_data():
    df = load_canonical_data()
    df["match_date"] = pd.to_datetime(df["match_date"], errors="coerce")
    df["reg_home_goals"] = pd.to_numeric(df["reg_home_goals"], errors="coerce")
    df["reg_away_goals"] = pd.to_numeric(df["reg_away_goals"], errors="coerce")
    df = df.dropna(subset=["match_date", "reg_home_goals", "reg_away_goals"]).copy()
    df["total_goals"] = df["reg_home_goals"] + df["reg_away_goals"]
    df["result"] = "Draw"
    df.loc[df["reg_home_goals"] > df["reg_away_goals"], "result"] = "Home Win"
    df.loc[df["reg_home_goals"] < df["reg_away_goals"], "result"] = "Away Win"
    return df.sort_values("match_date").reset_index(drop=True)

st.sidebar.title("UCL Intelligence")
st.sidebar.caption("Dashboard Navigation")
page = st.sidebar.radio(
    "Select Module",
    ["Overview", "Upcoming Fixture Intelligence", "Live Match Center",
     "Team Intelligence", "Player Analytics", "Weather & Stadium", "Data Explorer"]
)
st.sidebar.divider()
st.sidebar.caption("Historical coverage: 2010/11–2025/26")
st.sidebar.caption("Upcoming fixture analysis uses historical evidence only.")

author_photo = PROJECT_ROOT / "assets" / "washiul-istiak-hisham.jpg"
if author_photo.exists():
    st.sidebar.image(str(author_photo), width=140)
st.sidebar.caption("Project Author")
st.sidebar.markdown("**Washiul Istiak Hisham**  \nEEE, Bangladesh University of Engineering and Technology (BUET)")

try:
    df = get_data()
except Exception as exc:
    st.error(f"Historical dataset could not be loaded: {exc}")
    st.stop()

if page == "Overview":
    st.title("⚽ UCL Match Intelligence 2026")
    st.write("A data-driven UEFA Champions League historical analytics and team intelligence platform.")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Historical matches", f"{len(df):,}")
    c2.metric("Seasons", str(df["season"].nunique()))
    c3.metric("Teams", str(pd.unique(pd.concat([df["home_team_canonical"], df["away_team_canonical"]])).size))
    c4.metric("Goals", f"{int(df['total_goals'].sum()):,}")
    st.subheader("Recent historical matches")
    recent = df.tail(10).copy()
    recent["match_date"] = recent["match_date"].dt.strftime("%Y-%m-%d")
    st.dataframe(recent[["match_date", "season", "home_team_canonical", "away_team_canonical",
                         "reg_home_goals", "reg_away_goals", "stage"]],
                 use_container_width=True, hide_index=True)
    st.subheader("Platform modules")
    st.markdown("- **Upcoming Fixture Intelligence:** enter a future match-up and compare both teams using historical UCL form, venue records and head-to-head.\n- **Team Intelligence:** historical team performance, form and head-to-head.\n- **Data Explorer:** filter and inspect canonical match records.\n- **Player Analytics:** limited StatsBomb open-data coverage; not yet a complete player database.\n- **Weather & Stadium:** separate ERA5 research subset documents 428 matches across 49 stadiums; descriptive only.\n- **Live Match Center:** live provider integration is not connected.")

elif page == "Upcoming Fixture Intelligence":
    st.switch_page("pages/1_Match_Predictor.py")
    st.stop()

elif page == "Team Intelligence":
    st.title("🏆 Team Intelligence")
    st.caption("Historical UEFA Champions League performance. Statistics use regulation-time scores in the canonical dataset.")
    teams = sorted(set(df["home_team_canonical"].dropna()) | set(df["away_team_canonical"].dropna()))
    seasons = sorted(df["season"].dropna().unique())
    a, b = st.columns(2)
    with a:
        selected_team = st.selectbox("Select team", teams)
    with b:
        season_options = ["All seasons"] + seasons
        selected_season = st.selectbox("Season filter", season_options, index=0)
    team_df = df[(df["home_team_canonical"] == selected_team) | (df["away_team_canonical"] == selected_team)].copy()
    if selected_season != "All seasons":
        team_df = team_df[team_df["season"] == selected_season]
    team_df["is_home"] = team_df["home_team_canonical"] == selected_team
    team_df["gf"] = team_df.apply(lambda r: r["reg_home_goals"] if r["is_home"] else r["reg_away_goals"], axis=1)
    team_df["ga"] = team_df.apply(lambda r: r["reg_away_goals"] if r["is_home"] else r["reg_home_goals"], axis=1)
    team_df["outcome"] = "D"
    team_df.loc[team_df["gf"] > team_df["ga"], "outcome"] = "W"
    team_df.loc[team_df["gf"] < team_df["ga"], "outcome"] = "L"
    played = len(team_df)
    wins = int((team_df["outcome"] == "W").sum())
    draws = int((team_df["outcome"] == "D").sum())
    losses = int((team_df["outcome"] == "L").sum())
    points = wins * 3 + draws
    m1, m2, m3, m4, m5 = st.columns(5)
    m1.metric("Played", played)
    m2.metric("Wins", wins)
    m3.metric("Draws", draws)
    m4.metric("Losses", losses)
    m5.metric("Points", points)
    x1, x2, x3 = st.columns(3)
    x1.metric("Goals for", int(team_df["gf"].sum()))
    x2.metric("Goals against", int(team_df["ga"].sum()))
    x3.metric("Goal difference", int(team_df["gf"].sum() - team_df["ga"].sum()))
    st.subheader("Season-by-season performance")
    if not team_df.empty:
        season_stats = team_df.groupby("season").agg(
            played=("outcome", "size"),
            wins=("outcome", lambda s: int((s == "W").sum())),
            draws=("outcome", lambda s: int((s == "D").sum())),
            losses=("outcome", lambda s: int((s == "L").sum())),
            goals_for=("gf", "sum"),
            goals_against=("ga", "sum")
        ).reset_index()
        season_stats["points"] = season_stats["wins"] * 3 + season_stats["draws"]
        season_stats["goal_difference"] = season_stats["goals_for"] - season_stats["goals_against"]
        st.dataframe(season_stats.sort_values("season", ascending=False), use_container_width=True, hide_index=True)
        st.bar_chart(season_stats.set_index("season")[["wins", "draws", "losses"]])
        st.subheader("Recent form")
        recent_form = team_df.sort_values("match_date").tail(5).copy()
        st.write("  ·  ".join(recent_form["outcome"].tolist()) if not recent_form.empty else "No records.")
        recent_form["match_date"] = recent_form["match_date"].dt.strftime("%Y-%m-%d")
        st.dataframe(recent_form[["match_date", "home_team_canonical", "away_team_canonical",
                                  "reg_home_goals", "reg_away_goals", "outcome"]],
                     use_container_width=True, hide_index=True)
    else:
        st.info("No matches found for this selection.")
    st.subheader("Head-to-head")
    opponent = st.selectbox("Compare against", [t for t in teams if t != selected_team])
    h2h = df[
        ((df["home_team_canonical"] == selected_team) & (df["away_team_canonical"] == opponent)) |
        ((df["home_team_canonical"] == opponent) & (df["away_team_canonical"] == selected_team))
    ].sort_values("match_date", ascending=False)
    st.metric("Meetings in available dataset", len(h2h))
    if not h2h.empty:
        h2h_view = h2h[["match_date", "season", "home_team_canonical", "away_team_canonical",
                        "reg_home_goals", "reg_away_goals", "stage"]].copy()
        h2h_view["match_date"] = h2h_view["match_date"].dt.strftime("%Y-%m-%d")
        st.dataframe(h2h_view, use_container_width=True, hide_index=True)

elif page == "Data Explorer":
    st.title("🗂️ Historical Data Explorer")
    st.caption("Explore the verified canonical historical dataset (2010/11–2025/26).")
    seasons = ["All seasons"] + sorted(df["season"].dropna().unique())
    teams = ["All teams"] + sorted(set(df["home_team_canonical"].dropna()) | set(df["away_team_canonical"].dropna()))
    c1, c2, c3 = st.columns(3)
    with c1:
        season = st.selectbox("Season", seasons)
    with c2:
        team = st.selectbox("Team", teams)
    with c3:
        stage_values = ["All stages"] + sorted(df["stage"].dropna().astype(str).unique())
        stage = st.selectbox("Stage", stage_values)
    filtered = df.copy()
    if season != "All seasons":
        filtered = filtered[filtered["season"] == season]
    if team != "All teams":
        filtered = filtered[(filtered["home_team_canonical"] == team) | (filtered["away_team_canonical"] == team)]
    if stage != "All stages":
        filtered = filtered[filtered["stage"].astype(str) == stage]
    st.metric("Matching records", f"{len(filtered):,}")
    search = st.text_input("Search team names or match identifiers")
    if search.strip():
        mask = (
            filtered["home_team_canonical"].astype(str).str.contains(search, case=False, na=False) |
            filtered["away_team_canonical"].astype(str).str.contains(search, case=False, na=False) |
            filtered["canonical_match_id"].astype(str).str.contains(search, case=False, na=False)
        )
        filtered = filtered[mask]
    display = filtered.copy()
    display["match_date"] = display["match_date"].dt.strftime("%Y-%m-%d")
    columns = ["canonical_match_id", "match_date", "season", "home_team_canonical",
               "away_team_canonical", "reg_home_goals", "reg_away_goals", "stage", "round", "source"]
    st.dataframe(display[columns], use_container_width=True, hide_index=True)
    st.download_button("Download filtered CSV", data=filtered.to_csv(index=False).encode("utf-8"),
                       file_name="ucl_filtered_matches.csv", mime="text/csv")

elif page == "Player Analytics":
    st.title("👤 Player Analytics")
    st.caption("Event-derived player metrics from nine StatsBomb UCL finals (2010/11–2018/19); limited-sample analysis only.")
    stats_path = APP_DIR / "data" / "statsbomb_ucl_finals_player_match_stats.csv"
    coverage_path = APP_DIR / "data" / "statsbomb_ucl_finals_coverage.csv"
    if stats_path.exists():
        player_stats = pd.read_csv(stats_path)
        for col in ["minutes_from_position_segments", "passes_attempted", "passes_completed",
                    "shots", "goals", "shot_xg_sum", "key_passes_to_goals", "carries",
                    "dribbles", "ball_recoveries", "interceptions", "yellow_cards", "red_cards"]:
            player_stats[col] = pd.to_numeric(player_stats[col], errors="coerce").fillna(0)
        played = player_stats[player_stats["minutes_from_position_segments"] > 0].copy()
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Finals analysed", player_stats["match_id"].nunique())
        c2.metric("Player records", len(player_stats))
        c3.metric("Players with recorded minutes", played["player_id"].nunique())
        c4.metric("Event records parsed", "34,825")
        st.caption("Metrics are event counts and sums from the available match files, not official player ratings or full-season totals.")
        st.subheader("Player leaderboard")
        agg = played.groupby(["player_id", "player_name", "team"], as_index=False).agg(
            finals_played=("match_id", "nunique"),
            minutes=("minutes_from_position_segments", "sum"),
            goals=("goals", "sum"),
            shots=("shots", "sum"),
            xG=("shot_xg_sum", "sum"),
            key_passes_to_goals=("key_passes_to_goals", "sum"),
            passes_attempted=("passes_attempted", "sum"),
            passes_completed=("passes_completed", "sum"),
            carries=("carries", "sum"),
            dribbles=("dribbles", "sum"),
            ball_recoveries=("ball_recoveries", "sum"),
            interceptions=("interceptions", "sum"),
            yellow_cards=("yellow_cards", "sum"),
            red_cards=("red_cards", "sum")
        )
        agg["pass_accuracy_pct"] = (100 * agg["passes_completed"] / agg["passes_attempted"].where(agg["passes_attempted"] != 0)).round(1)
        sort_metric = st.selectbox("Rank players by", ["goals", "xG", "shots", "key_passes_to_goals",
                                                        "passes_completed", "carries", "ball_recoveries",
                                                        "minutes"])
        leaderboard = agg.sort_values([sort_metric, "minutes"], ascending=False)
        st.dataframe(leaderboard.head(20), use_container_width=True, hide_index=True)
        st.download_button("Download player leaderboard", data=leaderboard.to_csv(index=False).encode("utf-8"),
                           file_name="statsbomb_ucl_finals_player_leaderboard.csv", mime="text/csv")
        st.subheader("Match-level player records")
        search_name = st.text_input("Search player or team")
        detail = played.copy()
        if search_name.strip():
            mask = detail["player_name"].str.contains(search_name, case=False, na=False) | detail["team"].str.contains(search_name, case=False, na=False)
            detail = detail[mask]
        detail_cols = ["season", "match_date", "home_team", "away_team", "score", "player_name", "team",
                       "minutes_from_position_segments", "goals", "shots", "shot_xg_sum",
                       "passes_attempted", "passes_completed", "key_passes_to_goals",
                       "carries", "dribbles", "ball_recoveries", "interceptions", "yellow_cards", "red_cards"]
        st.dataframe(detail[detail_cols].sort_values(["match_date", "team", "player_name"]),
                     use_container_width=True, hide_index=True)
        st.download_button("Download player match data", data=player_stats.to_csv(index=False).encode("utf-8"),
                           file_name="statsbomb_ucl_finals_player_match_stats.csv", mime="text/csv")
    else:
        st.warning("Player match data is not available in this deployment yet.")
    if coverage_path.exists():
        player_coverage = pd.read_csv(coverage_path)
        st.subheader("Coverage boundary")
        st.dataframe(player_coverage[["date", "season", "home_team", "away_team",
                                      "home_score", "away_score", "stadium"]],
                     use_container_width=True, hide_index=True)
    st.warning("This dataset covers nine finals only. It is not complete UCL season coverage, and no StatsBomb 360 data was found in the audited sample. Zero-minute lineup-sheet entries are excluded from played-player leaderboards.")
    st.caption("Source: StatsBomb Open Data (Hudl). Public research outputs must credit StatsBomb and use its logo as requested in the source repository README. Methodology: 09_Documentation/STATSBOMB_PLAYER_DATA_INGESTION_AUDIT_2026-12-09.md.")
elif page == "Weather & Stadium":
    st.title("🌦️ Weather & Stadium Intelligence")
    st.caption("Separate descriptive research subset; not part of the canonical prediction feature matrix.")
    c1, c2, c3 = st.columns(3)
    c1.metric("Weather-linked matches", "428")
    c2.metric("Stadiums", "49")
    c3.metric("Canonical coverage", "20.17%")
    st.info("The completed research report covers 428 matches across 49 stadiums and 12 seasons (2010/11–2021/22), using ERA5 historical reanalysis. The weather-enriched file is a separate research artifact and is not loaded into this dashboard as a match-level table.")
    st.markdown("**Interpretation and limitations**")
    st.markdown("""- ERA5 values are reanalysis estimates, not direct measurements inside stadiums.
- The nearest hourly observation was within 30 minutes of kickoff for all 428 matches, but was not consistently pre-kickoff.
- Stadium capacity metadata is incomplete.
- Weather is descriptive only and is excluded from the current prediction models.
- No synthetic weather observations or inferred stadium attributes are used.""")
    st.caption("Full methodology and quality audit: 08_Research_Report/WEATHER_AND_STADIUM_ANALYSIS_FINAL_REPORT.md")

elif page == "Live Match Center":
    st.title("📡 Live Match Center")
    st.info("Live fixtures and scores are not connected to a verified provider. This module is intentionally disabled rather than displaying stale or fabricated live data.")
    st.markdown("The historical prediction models do not consume live scores or live match events.")

