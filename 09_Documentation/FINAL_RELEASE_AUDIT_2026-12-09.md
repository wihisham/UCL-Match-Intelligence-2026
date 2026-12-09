# Final Release Audit — UCL Match Intelligence 2026

**Audit date:** 9 December 2026  
**Repository:** `wihisham/UCL-Match-Intelligence-2026`  
**Branch:** `main`  
**Latest release commit:** `0a454075468aa005b3a450bf28122b9b0ecb6364`  
**Dashboard source commit:** `e65d5e8ad99ff8e8ea7403f8fd8e52c16497c14a`  
**Scope:** canonical data package, model registry and artifacts, dashboard source, historical predictor, automated tests, README and research documentation.

## 1. Release summary

The repository contains a curated canonical dataset of 2,122 UCL matches across 16 completed seasons (2010/11–2025/26), a 48-feature model contract, four serialized estimator artifacts, chronological evaluation outputs, supplementary player-event and weather/stadium research subsets, and a multi-module Streamlit dashboard.

The Match Predictor has been returned to a **historical-only workflow**. It does not use a 2026/27 upcoming-fixture feed. Users select a completed season, two teams and a past date. The feature builder excludes matches on the selected date and all later matches. The saved Logistic Regression and Poisson artifacts are loaded without retraining.

## 2. Repository and artifact checks

| Check | Result | Evidence |
|---|---|---|
| Canonical historical dataset present | PASS | Dashboard data package and project documentation |
| Model-ready dataset and feature schema documented | PASS | Model and feature-engineering artifacts |
| Four saved estimator artifacts registered | PASS | `10_Streamlit_Dashboard/models/model_registry.json` |
| 48 feature names recorded per model | PASS | Model registry |
| Model paths portable | PASS | Registry stores artifact filenames; loader resolves within local models directory |
| Model feature count/order validation | PASS IN SOURCE | `utils/model_loader.py` |
| Strict pre-date feature cutoff | PASS IN SOURCE | `utils/feature_builder.py` |
| Same-team and season-anchor validation | PASS | Automated test suite |
| Player coverage limitations disclosed | PASS | Player dashboard and ingestion audit |
| Weather coverage and limitations disclosed | PASS | Weather dashboard and report |
| Live-score integration | DISABLED / DOCUMENTED | No verified live provider connected |
| Upcoming fixture prediction feed | NOT INCLUDED | Current predictor is manual historical mode |

## 3. Model evaluation snapshot

The frozen chronological partition contains 1,464 training matches, 275 validation matches and 383 test matches.

| Task | Model | Test result |
|---|---|---:|
| Match result | Logistic Regression C=10 | Accuracy 0.5457; Macro F1 0.4138 |
| Home goals | Scaled Poisson | MAE 1.2105; R² 0.0478 |
| Away goals | Scaled Poisson | MAE 1.0334; R² 0.0960 |
| Total goals | Dummy Mean | MAE 1.5417; R² -0.0396 |

Draw recognition is weak (draw F1 0.07). The total-goals estimator is a constant mean baseline, not a fixture-specific learned model. The probabilities shown in the historical interface are raw model probabilities and have not been demonstrated to be calibrated.

## 4. Dashboard source review

- **Overview:** loads canonical historical match data and reports aggregate coverage.
- **Match Predictor:** supports past-date feature generation and saved-model inference; it shows Home Win / Draw / Away Win probabilities, home/away goal estimates and a clearly labelled constant total-goals baseline.
- **Team Intelligence:** reports historical W/D/L, points, goals and head-to-head summaries using regulation-time scores.
- **Player Analytics:** exposes event-derived data from nine StatsBomb finals and explicitly warns about sample limitations.
- **Weather & Stadium:** reports the 428-match, 49-stadium ERA5 subset as descriptive research, not a predictive feature source.
- **Data Explorer:** supports filtering and CSV export.
- **Live Match Center:** intentionally disabled until a verified provider and permitted data access are available.

The UI and source review do not certify every interaction in a hosted browser. The hosted app should be checked after the latest source commit is deployed.

## 5. Automated QA

Workflow: `.github/workflows/dashboard-qa.yml`  
Test file: `tests/test_dashboard_prediction.py`  
Latest verified run: [Dashboard QA run #26](https://github.com/wihisham/UCL-Match-Intelligence-2026/actions/runs/48289748231)  
Commit tested: `0a454075468aa005b3a450bf28122b9b0ecb6364`

**PASS — 4 tests passed in 3.69 seconds on Python 3.12.**

The current test suite checks:

1. Rendering the six non-predictor dashboard modules without Streamlit exceptions.
2. Rendering the historical Match Predictor and checking its historical-only controls.
3. Strict exclusion of selected-date and later matches in the feature builder.
4. Running the historical predictor and checking that the three outcome percentages are finite, within range and sum to approximately 100%; home/away goal estimates and the total-goals baseline are present and non-negative.

The automated test command is:

```bash
python -m pip install -r 10_Streamlit_Dashboard/requirements.txt pytest
python -m pytest -q tests/test_dashboard_prediction.py
```

## 6. Research limitations

- Draw prediction remains weak.
- The test set is concentrated in the 2024/25 and 2025/26 league-phase format.
- Domestic form, lineups, injuries, transfers and live events are not included.
- Player metrics cover nine finals only.
- Weather enrichment covers 428 matches and is not consistently pre-kickoff.
- Stadium capacity metadata is incomplete.
- Probability calibration has not been established.
- Live data is not connected.
- Third-party source rights and attribution requirements differ; consult the licensing register.

These are research limitations, not defects that should be hidden by the dashboard.

## 7. Remaining hosted-release checks

The latest GitHub Actions run confirms the automated test suite, but the following checks require the hosted Streamlit service and a real browser session:

1. Confirm the hosted app has rebuilt from the latest commit.
2. Open every dashboard module and inspect the rendered page.
3. Run a historical test using two different teams and a valid past date.
4. Confirm the three displayed class probabilities total approximately 100%.
5. Confirm home-goal and away-goal estimates are finite and non-negative.
6. Confirm the total-goals output is identified as a baseline, not a learned score forecast.
7. Test player filters, leaderboard and CSV downloads.
8. Test Data Explorer filters and CSV export.
9. Inspect desktop and narrow viewport layouts.
10. Review hosted logs for import, file, deserialization or runtime errors.

## 8. Final status

| Area | Status |
|---|---|
| Repository documentation | Updated for historical-only scope |
| Model registry portability | PASS |
| Saved model artifacts | Registered and loadable in CI |
| Historical feature cutoff | PASS |
| Historical predictor AppTest | PASS |
| Dashboard module AppTest | PASS |
| Latest GitHub Actions QA | PASS — 4 tests (run #26) |
| Hosted Streamlit rebuild | Pending external confirmation |
| Hosted browser QA | Pending external confirmation |
| Full production certification | Not claimed |

A passing CI run is evidence of automated source-level and simulated-UI checks. It is not evidence that the hosted application has rebuilt or that every browser interaction has been manually verified.
