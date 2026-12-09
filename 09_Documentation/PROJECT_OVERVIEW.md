# UCL Match Intelligence 2026

## Project Scope
A reproducible UEFA Champions League historical analytics and machine-learning project covering match outcomes, goals, team performance, supplementary player events, and a limited stadium/weather research subset.

## Verified Coverage
- Canonical historical dataset: 2,122 matches, 2010/11–2025/26.
- Model dataset: 2,122 rows with 48 pre-match predictors and four targets.
- 2026/27 provisional data: maintained separately; excluded from canonical model training.
- Stadium/weather research subset: 428 matches, 49 stadiums, 2010/11–2021/22 (20.17% of canonical matches).
- Player metrics: event-derived appearance records for 334 player-match entries from nine StatsBomb UCL finals (2010–2019), using 34,825 source events. Penalty-shootout shots/goals are excluded; no 360 data in the audited sample.

## Objectives and Current Implementation
| Module | Current state |
|---|---|
| Match outcome prediction | Saved Logistic Regression pipeline; chronological evaluation completed |
| Home/away goal prediction | Saved Poisson Regression pipelines |
| Total-goals prediction | Dummy Mean baseline; not a match-specific learned model |
| Team analytics | Historical W/D/L, points, goals, form and head-to-head dashboard |
| Player analytics | Limited-sample player leaderboard and match-level metrics from nine finals; not full-season coverage |
| Stadium/weather | Separate descriptive research completed for 428 matches; not used by prediction models |
| Live Match Center | No verified live data provider connected |
| Data Explorer | Canonical match filtering and CSV export |

## Data and Methodology
- Canonical match IDs are unique and consistent across canonical and model datasets.
- Regulation-time goals are kept distinct from extra-time and penalty-shootout outcomes.
- The model feature contract contains 48 predictors and is aligned with the feature registry.
- Historical team-form features use prior matches only; same-day/future leakage counterfactual passed.
- Historical feature parity audit: 25 sampled matches × 48 features, 1,200 comparisons, zero mismatches.
- Missing early-history rolling aggregates are retained as missing and handled by the saved pipelines' fitted median imputers; they are not replaced with zero.
- Saved models were loaded and smoke-tested without refitting or overwriting.
- The 2026/27 provisional layer is not included in canonical model training.

## Model Evaluation
The final chronological test set contains 383 matches. Reported historical results:
- Match-result accuracy: 0.5457
- Match-result macro F1: 0.4138
- Match-result log loss: 0.9839
- Home-goals MAE: 1.2105
- Away-goals MAE: 1.0334
- Total-goals MAE: 1.5417

Draw prediction remains weak. The total-goals model is a Dummy Mean baseline. These results are retrospective evaluation metrics, not guarantees of future performance. See `06_Model_Evaluation/FINAL_MODEL_EVALUATION_AND_LIMITATIONS.md`.

## Stadium and Weather Research
The separate weather report documents 428 match-level ERA5 weather records linked to 49 stadiums across 12 seasons (2010/11–2021/22). The nearest hourly observation was within 30 minutes of kickoff for all 428 records, but observations were not consistently pre-kickoff. Therefore, the weather subset is descriptive and is not used by the existing prediction models. The report records incomplete stadium capacity metadata and source-specific redistribution considerations.

The weather research report is available at `08_Research_Report/WEATHER_AND_STADIUM_ANALYSIS_FINAL_REPORT.md`. The weather-enriched dataset is not assumed to be bundled in the Streamlit dashboard unless its file is explicitly present.

## Final Research Report and Release Audit

- Integrated research report: `08_Research_Report/UCL_MATCH_INTELLIGENCE_2026_FINAL_RESEARCH_REPORT.md`.
- Final release audit: `09_Documentation/FINAL_RELEASE_AUDIT_2026-12-09.md`.
- The model registry now uses portable dashboard-relative artifact filenames; live deployment verification remains a separate release gate.

## Dashboard
Streamlit application entrypoint: `10_Streamlit_Dashboard/app.py`.
Modules include Overview, Match Predictor, Team Intelligence, Player Analytics, Weather & Stadium, Live Match Center and Data Explorer. Player analytics remains explicitly sample-limited; live data remains provider-limited.

Configured Streamlit Community Cloud URL:
https://ucl-match-intelligence-2026-hsz3vpyadkg8x67zdzr26f.streamlit.app/

The current deployment state must be confirmed from the live service; a GitHub commit alone does not prove a successful cloud rebuild.

## Technology
Python, Pandas, NumPy, scikit-learn, SciPy, Joblib, Streamlit, Plotly, Google Colab, Google Drive and GitHub.

## Data Governance
- Preserve source identifiers and canonical identifiers separately.
- Record source attribution and licence conditions.
- Keep raw, processed and model-ready data distinct.
- Never fabricate missing data.
- Prevent target leakage and use chronological evaluation.
- Do not retrain or replace released model artifacts without an explicit, documented model-release decision.
