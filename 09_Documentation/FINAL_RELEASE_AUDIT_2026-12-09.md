# Final Release Audit — UCL Match Intelligence 2026

**Audit date:** 9 December 2026  
**Repository:** `wihisham/UCL-Match-Intelligence-2026`  
**Audited branch:** `main`  
**Scope:** repository source, saved model registry, dashboard package, research artifacts and release-readiness evidence.

## 1. Release summary

The project has a coherent research repository, a 2,122-match canonical dataset, 48-feature model contract, four packaged estimator artifacts, historical evaluation outputs and a Streamlit dashboard. The final documentation pass adds an integrated research report and updates project entry-point documentation.

A portability defect was identified in the reusable dashboard model registry: it contained absolute Google Drive paths that are not valid in a normal Streamlit deployment. The registry now stores artifact filenames, and the reusable model loader resolves them relative to the dashboard's `models/` directory. The loader also checks registered feature counts and feature order where estimator metadata is available.

**This audit does not certify the hosted dashboard as fully released.** The live service must complete a fresh rebuild and interactive smoke test.

## 2. Repository and artifact checks

| Check | Result | Evidence |
|---|---|---|
| Canonical historical data present | PASS | Dashboard data directory contains canonical CSV |
| Model-ready dataset present | PASS | Dashboard data directory contains 2,122-row model dataset |
| Four saved model files present | PASS | Dashboard models directory listing |
| Model registry has four model entries | PASS | Registry source inspection |
| Feature schema recorded | PASS | 48 names per model in registry |
| Registry paths portable | FIXED | Absolute Drive paths replaced with artifact filenames |
| Reusable loader resolves local artifacts | FIXED IN SOURCE | Relative resolution and validation added |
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

These are historical evaluation results read from committed artifacts. They are not fresh inference results generated during this audit. Draw recognition is weak and the total-goals estimator is a baseline, not a learned match-specific predictor.

## 4. Dashboard source review

- Overview reads the canonical historical dataset and reports coverage.
- Match Predictor loads the four saved dashboard artifacts and constructs a 48-feature row.
- Team Intelligence uses regulation-time goals for historical W/D/L and head-to-head statistics.
- Data Explorer supports filtering and CSV export.
- Player Analytics explicitly states its nine-final sample limitation.
- Weather & Stadium explicitly describes ERA5 as descriptive reanalysis.
- Live Match Center is intentionally disabled pending a verified provider and permitted access.

The source review found no basis to claim that every interactive control, mobile layout, chart or download has passed a live browser test.

## 5. Known limitations and release blockers

### Must verify before calling the hosted release complete

1. Open the deployed Streamlit URL after the latest GitHub commit and confirm the new build completed.
2. Navigate through every dashboard module.
3. Run at least one prediction using two distinct teams and a valid fixture date/season anchor.
4. Confirm the three outcome probabilities are finite and sum to approximately 1.0.
5. Confirm home-goal and away-goal outputs are finite and non-negative.
6. Confirm the total-goals output is labelled as a Dummy Mean baseline.
7. Test the player leaderboard, filters and CSV downloads.
8. Test Data Explorer filters and CSV export.
9. Check the application at desktop and narrow/mobile viewport widths.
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

## 6. Model artifact protection

No model was retrained or replaced during this final documentation and portability pass. The dashboard model filenames remain:

- `match_result_logistic_regression_c10.joblib`
- `home_goals_poisson_regression.joblib`
- `away_goals_poisson_regression.joblib`
- `total_goals_dummy_mean.joblib`

Any future model replacement should require a separate documented evaluation, artifact hash, metadata update and release decision.

## 7. Final status

**Repository documentation:** ready for review.  
**Model registry portability:** corrected in source.  
**Dashboard source review:** completed.  
**Fresh model inference test:** pending runtime execution.  
**Live browser QA:** pending.  
**Streamlit hosted rebuild confirmation:** pending.  
**Final production release certification:** pending the checks above.

Do not describe the release as fully production-verified until the runtime and hosted checks are complete.
