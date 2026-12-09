# Final Release Audit — UCL Match Intelligence 2026

**Audit date:** 9 December 2026  
**Repository:** `wihisham/UCL-Match-Intelligence-2026`  
**Audited branch:** `main`  
**Scope:** repository source, saved model registry, dashboard package, prediction test harness and release-readiness evidence.

## 1. Release summary

The project contains a 2,122-match canonical dataset, a 48-feature model contract, four packaged estimator artifacts, chronological evaluation outputs and a Streamlit dashboard. The integrated research report and project documentation are committed.

A portability defect was corrected in the reusable model registry and loader: artifact filenames are now resolved relative to the dashboard's `models/` directory rather than machine-specific Google Drive paths. The loader validates registered feature counts and feature order where estimator metadata is available.

The prediction feature builder now rejects a season anchor that belongs to a different UCL season than the selected fixture. The predictor UI labels the anchor generically and explains that it must be the actual first UCL match date for that season.

**Automated model and Streamlit UI smoke tests passed on GitHub Actions.** Hosted browser QA and Streamlit rebuild confirmation are still outstanding, so this audit does not certify the hosted dashboard as fully production-verified.

## 2. Repository and artifact checks

| Check | Result | Evidence |
|---|---|---|
| Canonical historical data present | PASS | Dashboard data directory contains canonical CSV |
| Model-ready dataset present | PASS | Dashboard data directory contains model dataset |
| Four saved model files present | PASS | Dashboard models directory listing |
| Model registry has four model entries | PASS | Registry source inspection |
| Feature schema recorded | PASS | 48 names per model in registry |
| Registry paths portable | PASS | Relative artifact filenames |
| Reusable loader resolves local artifacts | PASS IN SOURCE | Relative resolution and schema validation |
| Prediction feature builder checks season-anchor alignment | PASS | Included in successful automated tests |
| Player sample and coverage caveats documented | PASS | Dashboard README and player audit |
| Weather coverage and limitations documented | PASS | Weather report and dashboard |
| Live-data provider not connected | DOCUMENTED | Live Match Center remains disabled |

## 3. Prediction model evaluation evidence

The committed final evaluation artifact reports a chronological split of 1,464 training matches, 275 validation matches and 383 test matches.

| Task | Model | Main test metric |
|---|---|---:|
| Match result | Logistic Regression C=10 | Accuracy 0.5457; Macro F1 0.4138 |
| Home goals | Scaled Poisson | MAE 1.2105; R² 0.0478 |
| Away goals | Scaled Poisson | MAE 1.0334; R² 0.0960 |
| Total goals | Dummy Mean | MAE 1.5417; R² -0.0396 |

These are historical evaluation results read from committed artifacts. The smoke tests additionally exercised fresh inference from the saved artifacts, but they do not replace the held-out historical evaluation. Draw recognition is weak and the total-goals estimator is a baseline, not a learned match-specific predictor.

## 4. Dashboard source review

- Overview reads the canonical historical dataset and reports coverage.
- Match Predictor loads the four saved dashboard artifacts and constructs a 48-feature row.
- Team Intelligence uses regulation-time goals for historical W/D/L and head-to-head statistics.
- Data Explorer supports filtering and CSV export.
- Player Analytics explicitly states its nine-final sample limitation.
- Weather & Stadium explicitly describes ERA5 as descriptive reanalysis.
- Live Match Center is intentionally disabled pending a verified provider and permitted access.

The source review and Streamlit AppTest checks do not replace a live browser test of every interactive control, chart, download or responsive layout.

## 5. Automated QA results

The repository includes `tests/test_dashboard_prediction.py` and the active GitHub Actions workflow `.github/workflows/dashboard-qa.yml`.

The six automated tests cover:

1. Loading all four model artifacts and checking the 48-feature schema.
2. Building a complete, correctly ordered 48-feature pre-match row.
3. Running all four saved estimators and validating finite outputs and normalized result probabilities.
4. Rejecting same-team fixtures and cross-season anchor mismatches.
5. Rendering the six non-predictor dashboard modules through Streamlit AppTest.
6. Rendering the Match Predictor page and executing its prediction button path through Streamlit AppTest.

**PASS — GitHub Actions run #6 succeeded** (run ID: `48284624856`). The test log confirms **6 passed in 3.62 seconds**. Dependency installation and the test step completed successfully. Earlier run #5 also passed its four-test version.

Local command:

```bash
python -m pip install -r 10_Streamlit_Dashboard/requirements.txt pytest
python -m pytest -q tests/test_dashboard_prediction.py
```

## 6. Remaining release blockers

### Must verify before calling the hosted release complete

1. Open the deployed Streamlit URL after the latest commit and confirm the new build completed.
2. Navigate through every dashboard module in the hosted browser.
3. Run at least one prediction in the hosted app using two distinct teams and a valid fixture date/season anchor.
4. Confirm the three outcome probabilities are finite and sum to approximately 1.0.
5. Confirm home-goal and away-goal outputs are finite and non-negative.
6. Confirm the total-goals output is labelled as a Dummy Mean baseline.
7. Test the player leaderboard, filters and CSV downloads.
8. Test Data Explorer filters and CSV export.
9. Check desktop and narrow/mobile viewport widths.
10. Confirm Streamlit logs contain no import, missing-file, model deserialization or runtime errors.

### Research limitations that are not deployment bugs

- Draw prediction remains weak.
- Test results are dominated by 2024/25 and 2025/26.
- Domestic form, injuries, lineups, transfers and live information are not included.
- Player metrics cover nine finals only.
- Weather covers 428 matches and is not consistently pre-kickoff.
- Stadium capacity metadata is incomplete.
- Model probabilities have not been established as calibrated.
- Live data is not connected.

## 7. Model artifact protection

No model was retrained or replaced during this QA pass. The dashboard model filenames remain:

- `match_result_logistic_regression_c10.joblib`
- `home_goals_poisson_regression.joblib`
- `away_goals_poisson_regression.joblib`
- `total_goals_dummy_mean.joblib`

Any future model replacement should require a separate documented evaluation, artifact hash, metadata update and release decision.

## 8. Final status

**Repository documentation:** ready for review.  
**Model registry portability:** corrected in source.  
**Dashboard source review:** completed.  
**Season-anchor validation:** passed automated test.  
**Automated prediction and Streamlit UI QA:** PASS (6 tests; GitHub Actions run #6).  
**Fresh saved-model inference smoke test:** PASS.  
**Dashboard module AppTest rendering:** PASS.  
**Live hosted browser QA:** pending.  
**Streamlit hosted rebuild confirmation:** pending.  
**Final production release certification:** pending the hosted checks above.

Do not describe the hosted release as fully production-verified until the interactive and deployment checks are complete.


## 9. 2026/27 fixture predictor extension

Added `10_Streamlit_Dashboard/data/ucl_2026_27_league_phase_fixtures.csv` with 144 league-phase fixtures: 99 completed results and 45 scheduled matches in the 9 December 2026 snapshot. The Match Predictor now offers a preloaded fixture dropdown, single-fixture prediction and batch prediction/export for all scheduled fixtures.

Completed 2026/27 results are appended in memory to the prediction-history frame only. The canonical historical CSV, model-training dataset and saved model artifacts are not modified. Feature generation uses only matches dated before the selected fixture. Teams with no prior UCL record receive explicit zero-history features.

Automated tests now additionally verify fixture count/status coverage, feature completeness for a 2026/27 fixture and finite model outputs across all scheduled fixtures.

**Data boundary:** the fixture file is a static snapshot checked against UEFA's official page on 9 December 2026, not a live feed. It covers the league phase only; qualifying rounds and future knockout fixtures are not included. The schedule/results file must be updated as new results or schedule changes become official.
