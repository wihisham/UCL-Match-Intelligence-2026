# Final Release Audit — UCL Match Intelligence 2026

**Audit date:** 9 December 2026  
**Repository:** `wihisham/UCL-Match-Intelligence-2026`  
**Branch:** `main`  
**Release scope:** historical analytics, research artifacts, dashboard, tests and documentation  
**Status:** Release candidate; automated QA and hosted deployment verification are separate gates.

## 1. Project summary

The repository contains a curated canonical dataset of 2,122 UEFA Champions League matches across 16 completed seasons (2010/11–2025/26), a 48-feature model dataset, four serialized research estimators, chronological evaluation outputs, supplementary player-event and weather/stadium subsets, a Streamlit dashboard and research documentation.

The current dashboard's **Upcoming Fixture Intelligence** page accepts a manually selected future fixture date and two teams. It compares each team's historical UCL record, W/D/L counts, recent five-match UCL form, role-specific venue record and prior head-to-head meetings. It uses only canonical matches dated before the selected fixture date. It does not provide a predicted winner, upcoming-match W/D/L probabilities or score forecasts. No live fixture feed is connected.

## 2. Verified project scope and coverage

| Item | Recorded coverage |
|---|---:|
| Canonical UCL matches | 2,122 |
| Completed seasons | 2010/11–2025/26 |
| Model predictors | 48 |
| Chronological test matches | 383 |
| StatsBomb UCL finals | 9 (2010–2019) |
| Parsed StatsBomb events | 34,825 |
| StatsBomb player-match records | 334 |
| Weather-enriched matches | 428 |
| Weather-linked stadiums | 49 |
| Weather coverage | 12 seasons (2010/11–2021/22) |

The player-event and weather subsets are not full-coverage datasets. Their scope must remain explicit in public outputs.

## 3. Model evaluation snapshot

| Task | Estimator | Chronological test result |
|---|---|---:|
| Regulation-time match result | Logistic Regression (C=10) | Accuracy 0.5457; macro F1 0.4138; log loss 0.9839 |
| Home goals | Scaled Poisson Regression | MAE 1.2105; RMSE 1.5502; R² 0.0478 |
| Away goals | Scaled Poisson Regression | MAE 1.0334; RMSE 1.3253; R² 0.0960 |
| Total goals | Dummy Mean baseline | MAE 1.5417; RMSE 2.0004; R² -0.0396 |

Draw F1 is 0.07 (3 of 61 test draws correctly classified). The test period is heavily concentrated in the 2024/25 and 2025/26 league-phase format. Probability calibration has not been established. The total-goals estimator is a constant baseline, not a fixture-specific learned model. These are retrospective research results, not guarantees of future performance.

## 4. Dashboard source review

- **Overview:** historical dataset and competition summaries.
- **Upcoming Fixture Intelligence:** manual future fixture input with historical team and head-to-head evidence only.
- **Team Intelligence:** historical W/D/L, points, goals, form and head-to-head.
- **Player Analytics:** event-derived data from nine UCL finals only.
- **Weather & Stadium:** descriptive ERA5 subset; not used in the pre-match feature set.
- **Data Explorer:** historical record filters and CSV export.
- **Live Match Center:** intentionally disabled; no verified live provider is connected.

The upcoming-fixture page's evidence cutoff is strict: `match_date < fixture_date`. The page displays historical W/D/L counts, not percentages or model probabilities. Its limitations include the absence of domestic form, injuries, confirmed lineups, transfers, tactical changes and live match context.

## 5. Automated quality assurance

Workflow: `.github/workflows/dashboard-qa.yml`  
Test file: `tests/test_dashboard_prediction.py`

The latest previously verified successful run was [Dashboard QA run #30](https://github.com/wihisham/UCL-Match-Intelligence-2026/actions/runs/48297597681), testing commit `61d07c8353633f35f6598aac263dd3347a5beb9f`. That run predates the latest documentation changes and the final test cleanup; it is not represented as a test of the current HEAD.

A fresh QA run is required after the final test/documentation commits. The workflow runs on dashboard/test/workflow changes and can be inspected from the repository Actions tab.

Run locally from the repository root:

```bash
python -m pip install -r 10_Streamlit_Dashboard/requirements.txt pytest
python -m pytest -q tests/test_dashboard_prediction.py
```

## 6. Data, figures and licensing cautions

- Weather enrichment is descriptive: the nearest hourly ERA5 observation is within 30 minutes of kickoff but is not consistently before kickoff.
- Do not imply that weather values are stadium sensor readings or causal effects.
- Player event coverage is limited to nine finals.
- Check `DATA_SOURCES_AND_LICENSES.md` before redistributing source or derived data.
- The previously generated local PDF pack v1.2 is **not approved as a final public release**. Its weather temperature-category summary/visuals include values that have not been independently verified against the committed source tables. Regenerate the affected weather PDF from verified data before distributing that pack. The repository Markdown research report is the maintained report source.

## 7. Hosted deployment verification

Configured Streamlit app:  
https://ucl-match-intelligence-2026-hsz3vpyadkg8x67zdzr26f.streamlit.app/

A passing GitHub Actions workflow does not prove that Streamlit Community Cloud has rebuilt successfully or that every hosted interaction works. The following require a real hosted browser session:

1. Confirm the deployed commit is current and the app opens without runtime errors.
2. Open each enabled dashboard module.
3. Analyse a fixture using two teams and a future date; confirm only historical evidence and W/D/L counts appear.
4. Confirm no winner, outcome probability or score forecast is displayed.
5. Test player filters, Data Explorer filters and CSV downloads.
6. Inspect desktop and narrow viewport layouts.
7. Review hosted logs for import, file, deserialization or runtime errors.

## 8. Release decision

| Gate | Current status |
|---|---|
| Canonical dataset and coverage documentation | Documented |
| Model metrics and limitations | Documented |
| Upcoming Fixture Intelligence source review | Reviewed |
| README scope and wording | Corrected |
| Dashboard README | Aligned with current interface |
| Main research report | Version 1.3; aligned with current interface |
| Automated QA on current HEAD | Pending fresh run |
| Hosted Streamlit browser verification | Pending external browser check |
| Local PDF pack v1.2 | Hold; weather figures need verification and regeneration |

**Release recommendation:** Treat the GitHub repository as a release candidate until the fresh CI run passes and the hosted Streamlit app is checked. Do not distribute the old PDF pack as final. No additional dashboard features are required for this release; preserve the current historical-only scope and address only verified defects.
