# StatsBomb UCL Finals Player Data Ingestion Audit

Generated: 2026-12-09

## Scope
- Nine UEFA Champions League finals, 2010/11 through 2018/19.
- 34825 event records parsed; 334 lineup player-match records.
- Derived appearance-level player metrics only. This is not full-season coverage.
- Raw StatsBomb JSON is not redistributed here; source paths and Git blob hashes are recorded below.

## Source and attribution
Source: StatsBomb Open Data, https://github.com/hudl/open-data. The repository README asks that published/shared research, analysis or insights identify StatsBomb as the data source and use the StatsBomb logo from its media pack. Preserve that attribution in public-facing outputs. This derived CSV is not an official StatsBomb product.

## Metric definitions and caveats
- Passes completed: pass events without a StatsBomb pass outcome.
- Goals: shot events whose outcome is Goal.
- Shot xG: sum of event-level shot.statsbomb_xg values.
- Key passes to goals: pass events whose IDs are referenced by goal-shot key_pass_id.
- Minutes: sum of recorded lineup position intervals. Approximate; intervals may reflect tactical shifts and period conventions.
- Defensive/action counts are event counts, not official player ratings.
- Lineup sheets may include players without an active position interval; zero/blank minutes do not prove an on-pitch appearance.
- Do not compare these limited-final metrics directly with full-season totals or commercial StatsBomb IQ metrics.

## Validation
- Event and lineup JSON pairs successfully fetched: 9/9.
- Parsed event count: 34825.
- Parsed lineup player records: 334.
- Goal events parsed: 46.
- Unique player-match keys: 334/334.

## Source file inventory
| Match ID | Events | Lineup players | Event blob SHA | Lineup blob SHA |
|---|---:|---:|---|---|
| 18236 | 4326 | 36 | 508df7c7a0067640d2982ba9f4a27d3a0a5e02a6 | 592a9a0238a3d922aee8f9e11b67031a90ab046d |
| 18237 | 4695 | 36 | 88cfee9a95408cfc4443da5a7b1e9c3ff510f3f6 | 006afe70bfc4a34e52c9b0fe0b508074eae4ef95 |
| 18240 | 3338 | 36 | 7083dd36cced4e85e711f2c19c7c61c13335affe | 64b2abe8a1be74ef0a82258028247a0f91cdaf3f |
| 18241 | 4263 | 36 | f84bbb3f0fcf56c3c9aed33db653905ee7042ba7 | f5c593ba888e0c9acfeaf8a74e9b0c981510239d |
| 18242 | 3433 | 36 | 4d1e801083238be8a41de925c35daf7fe993cd8f | e911e8f55473e9b603e391db85c70e366f4172a3 |
| 18243 | 4708 | 36 | 1d3a93bc7d7253c56f1e23ce8da2a8e9cb2811b4 | ad558eeb76943edc84db86505a3ba822a087e85c |
| 18244 | 3400 | 36 | c70ab4a3eababf37b1c8938be02f3db713e5aed2 | 41a5a748e5c7a26128c8a8912cc7187eed3f2c31 |
| 18245 | 3497 | 36 | d84bfaa25b94df70a98490affa0ec39fc81b0d20 | 98023c2bb18e045ad121159bd358862d63fc26f3 |
| 22912 | 3165 | 46 | c34478310e7b75f9ba6521ac41275eef6fa293e0 | eba98de0f08cb35d0a3bfa122e0f117fce5fb54f |
