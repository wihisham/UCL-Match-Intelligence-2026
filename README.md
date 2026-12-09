# UCL Match Intelligence 2026

<p align="center">
  <img src="assets/washiul-istiak-hisham.jpg" alt="Washiul Istiak Hisham" width="150" />
</p>

<h1 align="center">UCL Match Intelligence 2026</h1>

<p align="center">
  <strong>A reproducible UEFA Champions League historical analytics and machine-learning research project.</strong><br />
  Historical Match Intelligence · Team Analytics · Player Event Analysis · Weather & Stadium Research
</p>

<p align="center">
  <a href="https://github.com/wihisham/UCL-Match-Intelligence-2026/actions/workflows/dashboard-qa.yml"><img src="https://github.com/wihisham/UCL-Match-Intelligence-2026/actions/workflows/dashboard-qa.yml/badge.svg" alt="Dashboard QA" /></a>
  <img src="https://img.shields.io/badge/Python-3.12-blue?logo=python" alt="Python 3.12" />
  <img src="https://img.shields.io/badge/Streamlit-1.52.2-red?logo=streamlit" alt="Streamlit" />
  <img src="https://img.shields.io/badge/scikit--learn-1.6.1-orange?logo=scikitlearn" alt="scikit-learn" />
</p>

## Author

**Washiul Istiak Hisham**  
Department of Electrical and Electronic Engineering (EEE)  
Bangladesh University of Engineering and Technology (BUET)

- GitHub: [@wihisham](https://github.com/wihisham)
- Email: [wihisham2005@gmail.com](mailto:wihisham2005@gmail.com)

---

## Project overview

UCL Match Intelligence 2026 is a football data research project built around UEFA Champions League historical records. It combines source reconciliation, a canonical match dataset, exploratory analysis, pre-match team-form features, chronological machine-learning evaluation and a Streamlit dashboard.

The project is designed as a transparent and reproducible research prototype. The dashboard's Upcoming Fixture Intelligence module accepts a manually entered future match-up and compares both teams using historical UCL evidence only. Any W/D/L percentages shown in this context are descriptive frequencies calculated from completed historical matches, not estimates of the upcoming fixture's chances. The dashboard does not provide a predicted winner, upcoming-match W/D/L probabilities or score forecasts.

## Project at a glance

| Component | Coverage |
|---|---:|
| Canonical historical matches | **2,122** |
| Completed seasons | **2010/11–2025/26** |
| Model predictors | **48** |
| Chronological test matches | **383** |
| Weather-enriched subset | **428 matches / 49 stadiums** |
| StatsBomb UCL finals sample | **9 finals** |
| Parsed StatsBomb event records | **34,825** |
| StatsBomb player-match records | **334** |

Coverage differs by source. Supplementary player and weather figures do not imply complete information for every canonical match.

## Research visualizations

The following figures are the **original PNG outputs embedded in the committed Google Colab research notebook**, exported directly from the notebook rather than redrawn. They summarize historical EDA; they are not live or upcoming-match forecasts.

### Historical competition and scoring patterns

![Matches by season](assets/figures/notebook/01_matches_by_season.png)

![Average goals per match by season](assets/figures/notebook/02_average_goals_by_season.png)

![Regulation-time match result distribution](assets/figures/notebook/03_match_result_distribution.png)

![UCL scoreline frequency matrix](assets/figures/notebook/09_ucl_scoreline_frequency_matrix.png)

### Retrospective model evaluation

![Chronological train validation test split](assets/figures/chronological_split.svg)

![Class-wise F1 scores](assets/figures/classwise_f1.svg)

The draw-class F1 score is notably weak (0.07), so overall accuracy should not be read as balanced performance across all three outcomes.

### Weather and stadium research

![Weather temperature distribution](assets/figures/notebook/15_weather_temperature_distribution.png)

![Weather variable correlation matrix](assets/figures/notebook/23_weather_correlation_matrix.png)

![Mean goals by temperature category](assets/figures/notebook/27_mean_goals_by_temperature_category.png)

Weather is a separate descriptive subset (428 of 2,122 matches). Its nearest-hourly observations are not consistently pre-kickoff, so these charts are not evidence of causal effects and weather is excluded from the pre-match model.


## Research modules

- **Historical Match Intelligence:** Results, score patterns, season trends and source-reconciled match records.
- **Team Analytics:** Historical team performance, recent UCL form and head-to-head summaries.
- **Upcoming Fixture Intelligence:** Manual future fixture input with historical team form, overall and venue-specific records, and head-to-head comparisons.
- **Player Analytics:** Event-derived metrics from nine StatsBomb UCL finals only.
- **Weather & Stadium Research:** Descriptive ERA5 weather enrichment and venue metadata.
- **Data Explorer:** Filter and export canonical historical match records.
- **Live Match Center:** Visible as a disabled module; no live-score provider is connected.

## Machine-learning evaluation

The selected estimators are frozen, serialized artifacts. The dashboard loads them and does not retrain them.

| Task | Selected estimator |
|---|---|
| Regulation-time match result | Logistic Regression (C=10) |
| Regulation-time home goals | Scaled Poisson Regression |
| Regulation-time away goals | Scaled Poisson Regression |
| Regulation-time total goals | Dummy Mean baseline |

The final chronological test set contains **383 matches**.

| Metric | Test result |
|---|---:|
| Match-result accuracy | **0.5457** |
| Match-result macro F1 | **0.4138** |
| Match-result log loss | **0.9839** |
| Home-goals MAE | **1.2105** |
| Away-goals MAE | **1.0334** |
| Total-goals MAE (Dummy Mean) | **1.5417** |

The result classifier has weak draw recognition (draw F1: 0.07). The goal models have limited explanatory power, and the total-goals baseline has negative test R². These are retrospective research metrics, not guarantees of individual-match accuracy or future performance. See [Final Model Evaluation](06_Model_Evaluation/FINAL_MODEL_EVALUATION_AND_LIMITATIONS.md).

## Methodology and data integrity

- The canonical dataset covers completed seasons from 2010/11 through 2025/26.
- The model uses 48 pre-match features derived from historical UCL results.
- Feature generation applies a strict date cutoff: matches on the selected date and later matches are excluded.
- Same-date fixtures are kept together in chronological data partitioning.
- Regulation-time goals are kept separate from extra-time and penalty-shootout scores.
- Missing source information is not silently treated as a verified observation.
- Weather and player-event subsets are documented separately and are not silently added to the prediction feature matrix.
- Saved model artifacts are loaded from paths relative to the dashboard package.

## Dashboard

**Streamlit app:** https://ucl-match-intelligence-2026-hsz3vpyadkg8x67zdzr26f.streamlit.app/

The dashboard contains Overview, Upcoming Fixture Intelligence, Team Intelligence, Player Analytics, Weather & Stadium, Data Explorer and a disabled Live Match Center. Upcoming Fixture Intelligence accepts a manually selected future date and two teams, then compares each team's overall UCL record (including historical W/D/L counts), last-five UCL form, venue-specific record and previous head-to-head meetings using only canonical matches before the fixture date. The W/D/L counts are retrospective summaries of the selected historical sample; they are not forecast probabilities for the selected fixture. The interface does not produce a winner call, upcoming-match W/D/L probabilities or score forecasts. The saved ML models remain part of the historical research and evaluation archive, not this upcoming-fixture interface.

The hosted app must be checked after each deployment rebuild. A passing GitHub Actions run verifies the automated test suite, but does not by itself certify the hosted browser session or deployment availability.

## Repository structure

```text
UCL-Match-Intelligence-2026/
├── 02_Processed_Data/
├── 03_Exploratory_Analysis/
├── 04_Feature_Engineering/
├── 05_ML_Models/
├── 06_Model_Evaluation/
├── 08_Research_Report/
├── 09_Documentation/
├── 10_Streamlit_Dashboard/
│   ├── data/
│   ├── models/
│   ├── pages/
│   └── utils/
├── assets/\n│   └── figures/notebook/  # Original Colab PNG figures
├── tests/
├── .github/workflows/
├── README.md
└── DATA_SOURCES_AND_LICENSES.md
```

Some raw source snapshots, API caches and intermediate artifacts are intentionally not included in this curated repository.

## Reproducibility

From the repository root:

```bash
python -m pip install -r 10_Streamlit_Dashboard/requirements.txt pytest
python -m pytest -q tests/test_dashboard_prediction.py
streamlit run 10_Streamlit_Dashboard/app.py
```

GitHub Actions runs the dashboard and prediction QA tests on pushes and pull requests affecting the dashboard, tests or workflow.

## Documentation

- [Project overview](09_Documentation/PROJECT_OVERVIEW.md)
- [Data acquisition strategy](09_Documentation/DATA_ACQUISITION_STRATEGY_v1.0.md)
- [Source registry](09_Documentation/source_registry_v2.csv)
- [Data dictionary](09_Documentation/data_dictionary_v2.csv)
- [Final research report](08_Research_Report/UCL_MATCH_INTELLIGENCE_2026_FINAL_RESEARCH_REPORT.md)
- [Final model evaluation and limitations](06_Model_Evaluation/FINAL_MODEL_EVALUATION_AND_LIMITATIONS.md)
- [Final release audit](09_Documentation/FINAL_RELEASE_AUDIT_2026-12-09.md)
- [Weather and stadium analysis](08_Research_Report/WEATHER_AND_STADIUM_ANALYSIS_FINAL_REPORT.md)
- [StatsBomb player-data audit](09_Documentation/STATSBOMB_PLAYER_DATA_INGESTION_AUDIT_2026-12-09.md)
- [Data sources and licences](DATA_SOURCES_AND_LICENSES.md)

## Important limitations

Historical W/D/L counts in the fixture-comparison module are retrospective descriptive statistics only. Any percentages calculated from those counts would also be historical frequencies, not the probability that a team will win, draw or lose the upcoming fixture.

1. The archived historical result classifier has weak draw recognition (draw F1: 0.07), and its probabilities have not been established as calibrated. It is not used to generate upcoming-fixture probabilities.
2. The final test set is heavily concentrated in the 2024/25 and 2025/26 league-phase format.
3. Domestic-league form, confirmed lineups, injuries, transfers and live match events are not included.
4. The player-event dataset covers nine UCL finals (2010–2019), not complete seasons or full player careers.
5. Weather enrichment covers 428 matches across 49 stadiums and is descriptive; the nearest hourly ERA5 observation is not consistently pre-kickoff.
6. Stadium identity and capacity metadata are incomplete.
7. Live-score integration is not connected.
8. A successful CI run does not replace hosted browser and deployment verification.

## Data attribution and licensing

This project combines sources with different licences and attribution requirements. No blanket licence is granted to third-party source data or derived materials. Review [DATA_SOURCES_AND_LICENSES.md](DATA_SOURCES_AND_LICENSES.md) before reuse or redistribution. Source terms can change and should be checked before external or commercial use.

---

<p align="center">
  <sub>UCL Match Intelligence 2026 · Research and analytics project by Washiul Istiak Hisham</sub>
</p>
