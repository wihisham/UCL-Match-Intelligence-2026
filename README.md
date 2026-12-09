# UCL Match Intelligence 2026

<p align="center">
  <img src="assets/washiul-istiak-hisham.jpg" alt="Washiul Istiak Hisham" width="160" />
</p>

<h1 align="center">UCL Match Intelligence 2026</h1>

<p align="center">
  <strong>A data-driven UEFA Champions League research and analytics project.</strong><br />
  Historical Match Intelligence · Machine Learning · Team Analytics · Player Analytics
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" alt="Python" />
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-red?logo=streamlit" alt="Streamlit" />
  <img src="https://img.shields.io/badge/scikit--learn-Machine%20Learning-orange?logo=scikitlearn" alt="scikit-learn" />
</p>

## Author

**Washiul Istiak Hisham**  
Department of Electrical and Electronic Engineering (EEE)  
Bangladesh University of Engineering and Technology (BUET)

- GitHub: [@wihisham](https://github.com/wihisham)
- Email: [wihisham2005@gmail.com](mailto:wihisham2005@gmail.com)

---

## Overview

UCL Match Intelligence 2026 is a football data research project focused on the UEFA Champions League. It brings together historical match results, team performance features, machine-learning models, supplementary player event data, stadium metadata and historical weather estimates.

The project aims to build a reproducible analytical foundation for understanding matches, evaluating predictive models and exploring competition trends across different tournament formats.

## Project at a Glance

| Component | Current coverage |
|---|---:|
| Canonical historical matches | **2,122** |
| Completed seasons | **2010/11–2025/26** |
| Weather-enriched matches | **428** |
| Stadiums in weather subset | **49** |
| StatsBomb UCL finals with event + lineup data | **9** |

Coverage varies by source. These figures do not imply complete player, stadium or weather information for every match.

## Research Modules

- **Match Intelligence:** Historical results, score patterns and competition trends.
- **Team Analytics:** Pre-match rolling form and team-level performance features.
- **Match Prediction:** Outcome probabilities and expected-goal estimates from evaluated machine-learning models.
- **Player Analytics:** Event-derived metrics for 334 player-match records across nine StatsBomb UCL finals (2010–2019); not full-season player coverage.
- **Stadium and Weather:** Venue metadata and ERA5 historical weather enrichment.
- **Data Explorer:** Curated datasets, documentation and reproducibility checks.

## Machine-Learning Evaluation

| Prediction task | Selected model |
|---|---|
| Match result | Logistic Regression (C=10) |
| Home goals | Poisson Regression |
| Away goals | Poisson Regression |
| Total goals | Dummy Mean baseline |

The final chronological test set contains **383 matches**.

| Metric | Test result |
|---|---:|
| Match-result accuracy | **0.5457** |
| Match-result macro F1 | **0.4138** |
| Match-result log loss | **0.9839** |
| Home-goals MAE | **1.2105** |
| Away-goals MAE | **1.0334** |
| Total-goals MAE | **1.5417** |

These are historical evaluation results, not guarantees of future-match accuracy. Draw prediction remains a notable weakness, and the test set is concentrated in the newer league-phase format. Full metrics and limitations are documented in `06_Model_Evaluation/FINAL_MODEL_EVALUATION_AND_LIMITATIONS.md`.

## Data and Methodology

- Predictive features are restricted to information available before kickoff.
- Historical team-form features use prior matches only; same-date fixtures are handled together.
- Regulation-time scores are kept distinct from extra-time and penalty-shootout outcomes.
- Missing data is not fabricated.
- The 2026/27 provisional data layer is kept separate from completed-season training data.
- Historical weather is treated as descriptive reanalysis, not direct stadium-sensor measurement or guaranteed pre-kickoff information.
- The final test set is reserved for evaluation and is not used for model tuning.

## Dashboard

The repository includes a Streamlit dashboard foundation and packaged datasets and model artifacts under `10_Streamlit_Dashboard/`.

Planned dashboard areas:

- Overview
- Match Predictor
- Live Match Center
- Team Intelligence
- Player Analytics
- Weather and Stadium
- Data Explorer

**Deployment:** The Streamlit Community Cloud app is configured at https://ucl-match-intelligence-2026-hsz3vpyadkg8x67zdzr26f.streamlit.app/. Hosting availability and the latest runtime build must be checked on the live service. Live scores still require a verified provider, coverage review and licensing.

## Repository Structure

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
├── assets/
│   └── washiul-istiak-hisham.jpg
├── README.md
├── requirements.txt
└── DATA_SOURCES_AND_LICENSES.md
```

Raw source snapshots, API caches and some intermediate artifacts are not included in this curated public repository.

## Technology

- Python, Pandas and NumPy
- Scikit-learn and SciPy
- Matplotlib
- Streamlit
- Joblib
- Requests

## Documentation

- [Project overview](09_Documentation/PROJECT_OVERVIEW.md)
- [Data acquisition strategy](09_Documentation/DATA_ACQUISITION_STRATEGY_v1.0.md)
- [Source registry](09_Documentation/source_registry_v2.csv)
- [Data dictionary](09_Documentation/data_dictionary_v2.csv)
- [Final research report](08_Research_Report/UCL_MATCH_INTELLIGENCE_2026_FINAL_RESEARCH_REPORT.md)
- [Final model evaluation and limitations](06_Model_Evaluation/FINAL_MODEL_EVALUATION_AND_LIMITATIONS.md)
- [Final release audit](09_Documentation/FINAL_RELEASE_AUDIT_2026-12-09.md)
- [Weather and stadium analysis](08_Research_Report/WEATHER_AND_STADIUM_ANALYSIS_FINAL_REPORT.md)
- [Data sources and licenses](DATA_SOURCES_AND_LICENSES.md)

## Important Limitations

- Player metrics are derived from 34,825 StatsBomb event records and 334 lineup records across nine UCL finals (2010–2019). Shootout shots/goals are excluded. No 360 data was found; this is not full-season player coverage. See `09_Documentation/STATSBOMB_PLAYER_DATA_INGESTION_AUDIT_2026-12-09.md`.
- Weather enrichment covers 428 of 2,122 canonical matches (20.17%), across 49 stadiums and seasons 2010/11–2021/22; it is a separate descriptive research subset.
- Stadium metadata and capacity information are incomplete.
- ERA5 weather values are reanalysis estimates, not direct measurements inside each stadium.
- The final test set is heavily concentrated in the newer league-phase format.
- Draw prediction remains a significant weakness of the current result classifier.
- Live-score integration and public dashboard availability depend on external services and hosting constraints.

## Data Attribution and Licensing

This project combines datasets with different licences and attribution requirements. No blanket licence is granted to third-party source data or derived materials. Review `DATA_SOURCES_AND_LICENSES.md` before reusing or redistributing any dataset. Some upstream data-rights questions remain subject to verification.

---

<p align="center">
  <sub>UCL Match Intelligence 2026 · Research and analytics project by Washiul Istiak Hisham</sub>
</p>
