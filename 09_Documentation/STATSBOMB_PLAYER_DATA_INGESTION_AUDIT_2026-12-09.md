# StatsBomb UCL Finals Player Data Ingestion Audit

Generated: 2026-12-09

## Scope
- Nine UEFA Champions League finals, 2010/11 through 2018/19.
- 34,825 source event records parsed; penalty-shootout period (period 5) shot events excluded from player shot, goal and xG metrics.
- 334 lineup player-match records retained; 30 match-play goals counted after excluding 15 shootout goals.
- Derived appearance-level player metrics only. This is not full-season coverage.
- Raw StatsBomb JSON is not redistributed here; source paths and Git blob hashes are retained in the original source inventory below.

## Source and attribution
Source: StatsBomb Open Data, https://github.com/hudl/open-data. The repository README asks that published/shared research, analysis or insights identify StatsBomb as the data source and use the StatsBomb logo from its media pack. Preserve that attribution in public-facing outputs. This derived CSV is not an official StatsBomb product.

## Metric definitions and caveats
- Penalty-shootout period events (period 5) are excluded from player shots, goals and xG so shootout kicks are not counted as match performance.
- Passes completed: pass events without a StatsBomb pass outcome.
- Goals: non-shootout shot events whose outcome is Goal.
- Shot xG: sum of non-shootout event-level shot.statsbomb_xg values.
- Key passes to goals: pass events whose IDs are referenced by goal-shot key_pass_id.
- Minutes: sum of recorded lineup position intervals. Approximate; intervals may reflect tactical shifts and period conventions.
- Defensive/action counts are event counts, not official player ratings.
- Lineup sheets may include players without an active position interval; zero/blank minutes do not prove an on-pitch appearance.
- Do not compare these limited-final metrics directly with full-season totals or commercial StatsBomb IQ metrics.

## Validation
- Event and lineup JSON pairs successfully fetched: 9/9.
- Parsed source event count: 34,825.
- Penalty-shootout shots excluded: 19; penalty-shootout goals excluded: 15.
- Parsed lineup player records: 334.
- Non-shootout goal events in derived player rows: 31.
- Unique player-match keys: 334/334.
