# UCL Match Intelligence 2026 — Streamlit Dashboard

A Streamlit interface for UEFA Champions League historical analytics and upcoming-fixture team intelligence.

## Run locally

From the repository root:

```bash
python -m pip install -r 10_Streamlit_Dashboard/requirements.txt pytest
streamlit run 10_Streamlit_Dashboard/app.py
```

## Modules

- **Overview:** historical dataset summary and competition trends.
- **Upcoming Fixture Intelligence:** manually enter a future fixture date and select home/away teams; compare historical UCL records, W/D/L counts, last-five UCL form, venue-specific records and previous head-to-head meetings using only completed matches before the selected date.
- **Team Intelligence:** historical W/D/L, points, goals for/against, season breakdown, recent form and head-to-head.
- **Data Explorer:** filter canonical historical match records and export filtered rows as CSV.
- **Player Analytics:** event-derived metrics from 334 player-match records and 34,825 events across nine UCL finals (2010–2019). This is not full-season player coverage; shootout shots/goals are excluded.
- **Weather & Stadium:** descriptive ERA5 research subset (428 matches, 49 stadiums, 2010/11–2021/22); not direct stadium-sensor data and not used in the pre-match feature set.
- **Live Match Center:** intentionally disabled until a verified live-data provider, coverage and licensing are established.

## Upcoming Fixture Intelligence: interpretation

The page displays historical evidence only:
- Overall UCL W/D/L counts, goals for/against and points/goals per match.
- Last five available UCL matches.
- Historical home-venue record for the selected home team.
- Historical away-venue record for the selected away team.
- Previous UCL head-to-head meetings.

The user manually enters the fixture date and teams; there is no live fixture feed. The page applies a strict date cutoff and excludes matches on the selected date and later dates. W/D/L values are counts of observed historical results, not forecast probabilities. The page does not produce a predicted winner, upcoming-match W/D/L probabilities or score forecasts.

Domestic-league form, injuries, confirmed lineups, transfers, tactical changes and live match context are not included.

## Archived model research

The repository retains four serialized estimators for retrospective research and evaluation:

| Task | Saved estimator | Test result |
|---|---|---:|
| Regulation-time match result | Logistic Regression, C=10 | Accuracy 0.5457; macro F1 0.4138; log loss 0.9839 |
| Home goals | Scaled Poisson Regression | MAE 1.2105 |
| Away goals | Scaled Poisson Regression | MAE 1.0334 |
| Total goals | Dummy Mean baseline | MAE 1.5417; R² -0.0396 |

The chronological test set contains 383 matches. Draw F1 is 0.07, and probability calibration has not been established. The total-goals estimator is a constant baseline, not a match-specific learned model. Saved estimators are not used by Upcoming Fixture Intelligence.

## Data coverage

- Canonical historical dataset: 2,122 matches, 2010/11–2025/26.
- Model dataset: 2,122 rows and 48 pre-match predictors.
- Player-event subset: nine UCL finals (2010–2019), 334 player-match records.
- Weather subset: 428 matches across 49 stadiums and 12 seasons (2010/11–2021/22).

Weather values are ERA5 reanalysis estimates. The nearest hourly observation was within 30 minutes of kickoff for the 428-match subset, but not consistently before kickoff. The weather subset is not part of the current pre-match feature matrix.

## Automated QA

The repository includes Streamlit AppTest checks for:
- Rendering the main dashboard modules.
- Rendering the Upcoming Fixture Intelligence page.
- Running the historical comparison interface without forecast outputs.
- Excluding selected-date and later matches from historical evidence.

Run from the repository root:

```bash
python -m pytest -q tests/test_dashboard_prediction.py
```

GitHub Actions workflow: `.github/workflows/dashboard-qa.yml`. A passing automated run does not replace a live browser test of the hosted app.

## Deployment

Configured Streamlit Community Cloud app:

https://ucl-match-intelligence-2026-hsz3vpyadkg8x67zdzr26f.streamlit.app/

A GitHub push may trigger a cloud rebuild, but successful deployment must be confirmed on the hosted app. See `09_Documentation/FINAL_RELEASE_AUDIT_2026-12-09.md`.

## Attribution

Player-event analysis is based on StatsBomb Open Data. Public research outputs must credit StatsBomb and follow its current attribution requirements. See the root `DATA_SOURCES_AND_LICENSES.md`.
