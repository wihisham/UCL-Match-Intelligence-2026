# Player Data Coverage Audit — 9 December 2026

## Executive finding

The current StatsBomb Open Data audit supports a narrow, transparent player-data module: nine UEFA Champions League finals from 2010/11 through 2018/19 have both event and lineup JSON files indexed. This is not complete player coverage for those seasons or for the Champions League as a whole.

## Verified coverage

- Nine UCL final matches have event JSON and lineup JSON availability recorded as `True` in the match-level audit.
- The match-level sample spans 2010/11–2018/19.
- The season coverage audit also lists one indexed match in each of 18 historical seasons, but this must not be confused with full event/lineup availability: the match-level event and lineup audit contains only the nine finals listed below.
- No 360 data is recorded for the audited sample.
- The repository contains the audit CSVs and a dashboard coverage inventory. The underlying event and lineup JSON files are not yet bundled into the dashboard's data directory.

## Match inventory

| Season | Date | Fixture | Score | Venue |
|---|---|---|---:|---|
| 2010/11 | 2011-05-28 | Barcelona vs Manchester United | 3–1 | Wembley Stadium |
| 2011/12 | 2012-05-19 | Bayern Munich vs Chelsea | 1–1 | Allianz Arena |
| 2012/13 | 2013-05-25 | Borussia Dortmund vs Bayern Munich | 1–2 | Wembley Stadium |
| 2013/14 | 2014-05-24 | Real Madrid vs Atlético Madrid | 4–1 | Estádio da Luz |
| 2014/15 | 2015-06-06 | Juventus vs Barcelona | 1–3 | Olympiastadion Berlin |
| 2015/16 | 2016-05-28 | Real Madrid vs Atlético Madrid | 1–1 | Stadio Giuseppe Meazza |
| 2016/17 | 2017-06-03 | Juventus vs Real Madrid | 1–4 | Principality Stadium |
| 2017/18 | 2018-05-26 | Real Madrid vs Liverpool | 3–1 | Olympic Stadium |
| 2018/19 | 2019-06-01 | Tottenham Hotspur vs Liverpool | 0–2 | Estádio Cívitas Metropolitano |

## Dashboard decision

The Player Analytics page now displays the nine-match coverage inventory, a CSV download, the coverage window and the zero-360-data limitation. It does not display player rankings or performance metrics because the underlying event and lineup files have not yet been ingested and reconciled with canonical match IDs.

## Next data-engineering requirements

1. Retrieve the official StatsBomb Open Data event and lineup JSON for these nine match IDs.
2. Preserve source match IDs and source player IDs; create explicit mapping to canonical match IDs.
3. Normalize player, team, event type, timestamp, period and location fields without discarding source fields.
4. Audit missing players, substitutions, own goals, penalties, event totals and team-score reconciliation against the match-level audit.
5. Only then build narrowly scoped final-match player metrics, clearly labelled as nine-final sample analysis.
6. Do not imply season-wide or all-competition player coverage, and do not claim 360 analysis.

## Audit inputs

- `09_Documentation/statsbomb_coverage_audit.csv`
- `09_Documentation/statsbomb_match_level_audit.csv`
- Dashboard inventory: `10_Streamlit_Dashboard/data/statsbomb_ucl_finals_coverage.csv`

The audit CSVs document the current evidence. Upstream data availability and licence terms should be checked again before redistributing raw event or lineup files.
