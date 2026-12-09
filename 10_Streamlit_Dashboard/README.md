# UCL Match Intelligence 2026 — Streamlit Dashboard

A Streamlit interface for historical UEFA Champions League analytics and research-model demonstrations.

## Run locally

From the repository root:

```bash
pip install -r 10_Streamlit_Dashboard/requirements.txt
streamlit run 10_Streamlit_Dashboard/app.py
```

## Modules

- **Overview:** historical dataset summary and recent results.
- **Match Explorer:** select a preloaded 2026/27 fixture or enter a season, teams and date manually; inspect historical team form and head-to-head records.
- **Team Intelligence:** historical W/D/L, points, goals for/against, season breakdown, recent form and head-to-head.
- **Data Explorer:** filters canonical match records and exports filtered rows as CSV.
- **Player Analytics:** event-derived metrics from 334 player-match records and 34,825 events across nine UCL finals (2010–2019). This is not full-season player coverage; shootout shots/goals are excluded.
- **Weather & Stadium:** descriptive ERA5 research subset (428 matches, 49 stadiums, 2010/11–2021/22); not direct stadium-sensor data and not used in prediction.
- **Live Match Center:** intentionally disabled until a verified live-data provider, coverage and licensing are established.

## Model inventory

| Task | Saved estimator | Interpretation |
|---|---|---|
| Match result | Logistic Regression, C=10 | Home/draw/away probabilities |
| Home goals | Scaled Poisson Regression | Expected regulation-time home goals |
| Away goals | Scaled Poisson Regression | Expected regulation-time away goals |
| Total goals | Dummy Mean | Constant baseline; not a match-specific learned forecast |

The four model artifacts are stored in `models/`. The registry uses artifact filenames, and the reusable loader resolves them relative to this directory. The loader validates the registered feature count and feature order where available.

## Prediction methodology and limitations

- The predictor uses UCL history only.
- The feature vector contains 48 pre-match predictors.
- Team-form features are computed from completed matches before the selected fixture date.
- The season anchor must be the actual first UCL match date and must belong to the same UCL season as the selected fixture.
- Domestic-league form, injuries, confirmed lineups, transfers and live market information are not included.
- Historical model evaluation does not establish future live forecasting performance.
- Draw prediction is weak; the total-goals estimator is a Dummy Mean baseline.
- Outputs are estimates, not guaranteed scores. This dashboard is for research and educational analysis, not wagering decisions.

## Automated QA

The repository includes Streamlit UI smoke tests for:

- Rendering the main dashboard modules with Streamlit AppTest.
- Rendering the preloaded-fixture selection mode.
- Rendering the manual season/team/date input mode.
- Checking fixture IDs, team pairs and date fields for basic structural validity.

Run from the repository root:

```bash
python -m pip install -r 10_Streamlit_Dashboard/requirements.txt pytest
python -m pytest -q tests/test_dashboard_prediction.py
```

GitHub Actions workflow: `.github/workflows/dashboard-qa.yml`. A passing automated run is useful evidence, but it does not replace a live browser test of the hosted app.

## Data coverage

- Canonical historical dataset: 2,122 matches, 2010/11–2025/26.
- Model dataset: 2,122 rows and 48 predictors.
- Player-event subset: nine UCL finals (2010–2019), 334 player-match records.
- Weather subset: 428 matches across 49 stadiums and 12 seasons (2010/11–2021/22).

Weather values are ERA5 reanalysis estimates. The nearest hourly observation was within 30 minutes of kickoff for the 428-match subset, but not consistently before kickoff. The weather subset is not part of the current model feature matrix.

## Evaluation

The committed chronological test set contains 383 matches:

- Match-result accuracy: 0.5457
- Match-result macro F1: 0.4138
- Match-result log loss: 0.9839
- Home-goals MAE: 1.2105
- Away-goals MAE: 1.0334
- Total-goals MAE: 1.5417

See `06_Model_Evaluation/FINAL_MODEL_EVALUATION_AND_LIMITATIONS.md` and `08_Research_Report/UCL_MATCH_INTELLIGENCE_2026_FINAL_RESEARCH_REPORT.md`.

## Deployment

Configured Streamlit Community Cloud app:

https://ucl-match-intelligence-2026-hsz3vpyadkg8x67zdzr26f.streamlit.app/

A GitHub push may trigger a cloud rebuild, but successful deployment must be confirmed on the hosted app. See `09_Documentation/FINAL_RELEASE_AUDIT_2026-12-09.md`.

## Attribution

Player-event analysis is based on StatsBomb Open Data. Public research outputs must credit StatsBomb and follow its current logo/attribution requirements. See the root `DATA_SOURCES_AND_LICENSES.md`.


## 2026/27 season fixtures and manual match explorer

The Match Predictor now includes a preloaded fixture snapshot for all 144 2026/27 league-phase matches (36 teams, eight matchdays): 99 completed results and 45 fixtures still marked scheduled in the 9 December 2026 snapshot.

- **2026/27 Season Fixtures:** choose a matchday and select a preloaded fixture without typing team names or a date.
- **Manual Input:** choose a season, home team, away team and match date.
- Both modes display historical team records, recent UCL matches and head-to-head history before the selected date.
- The explorer does not generate upcoming-match outcome predictions or wagering probabilities.
- Fixture metadata is a repository snapshot, not a live feed. Independently verify every fixture and result against UEFA before treating it as authoritative.
- 2026/27 results from the fixture CSV are deliberately not merged into canonical historical statistics until independently verified.
- Only league-phase fixture metadata is included; knockout pairings depend on later standings and draws.

Fixture source: UEFA's official 2026/27 league-phase fixtures and results page.
