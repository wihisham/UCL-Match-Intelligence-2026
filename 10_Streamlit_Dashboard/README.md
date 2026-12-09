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
- **Match Predictor:** builds the saved model's 48 pre-match features from completed UCL history and loads the existing model artifacts. It does not retrain or overwrite them.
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

The repository includes prediction and Streamlit UI smoke tests for:

- Loading all four registered model artifacts and checking the 48-feature schema.
- Building a pre-match feature row and checking output shape, order and missing values.
- Running all four saved estimators and validating finite outputs and normalized result probabilities.
- Rejecting same-team fixtures and season-anchor mismatches.
- Rendering the main dashboard modules with Streamlit AppTest.
- Rendering the Match Predictor page and executing its prediction button path with Streamlit AppTest.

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


## 2026/27 season fixture prediction

The Match Predictor now includes a preloaded fixture snapshot for all 144 2026/27 league-phase matches (36 teams, eight matchdays): 99 completed results and 45 fixtures still marked scheduled in the 9 December 2026 snapshot.

- Select a scheduled fixture from the dropdown; no team or date entry is needed.
- Run the saved models for one fixture or generate a batch table for all scheduled fixtures.
- Export the batch predictions as CSV.
- Completed 2026/27 league-phase results are added to a temporary prediction-history frame so later fixtures can use current-season UCL form. The canonical historical dataset, model-training dataset and saved model artifacts remain unchanged.
- A fixture's own result and every later-dated result are excluded from its feature row.
- Teams with no prior UCL history receive explicit zero-history features rather than missing values.
- The current snapshot is a manually versioned UEFA schedule/results extract checked on 9 December 2026. It is not a live auto-updating feed. Update the fixture CSV as new results and schedule changes are confirmed.
- Only the league phase is preloaded. Qualifying rounds and future knockout pairings are outside this file; knockout fixtures can be added after the relevant draw.

Fixture source: UEFA's official 2026/27 league-phase fixtures and results page.
