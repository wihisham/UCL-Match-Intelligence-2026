# UCL Match Intelligence 2026

**A data-driven UEFA Champions League research and analytics project.**

UCL Match Intelligence 2026 combines historical match data, team performance,
machine learning, player analytics, stadium information and historical weather
analysis to explore UEFA Champions League football.

## Project Scope

- Historical UCL match analysis: 2010/11–2025/26
- Separate provisional data layer: 2026/27
- Match outcome and goal prediction
- Team form and performance analytics
- Supplementary player event analysis
- Stadium and historical weather enrichment
- Research documentation and reproducibility audits
- Planned Streamlit-based live football intelligence dashboard

## Current Dataset

| Component | Coverage |
|---|---:|
| Canonical historical matches | 2,122 |
| Completed seasons | 2010/11–2025/26 |
| Weather-enriched matches | 428 |
| Verified stadiums in weather subset | 49 |
| StatsBomb UCL finals | 9 |

Coverage differs by data source. These figures do not imply complete player,
stadium or weather coverage for every historical match.

## Machine Learning

The current evaluated models include:

- Match result: Logistic Regression
- Home goals: Poisson Regression
- Away goals: Poisson Regression
- Total goals: Dummy Mean baseline

The chronological test set contains 383 matches. The final evaluation
is documented in `06_Model_Evaluation/`.

The test set was reserved for final evaluation and was not used for model tuning.
Reported results should be interpreted alongside the documented class imbalance,
competition-format changes and coverage limitations.

## Data and Methodology

- Only pre-match information is eligible for predictive features.
- Same-date fixtures are handled without allowing future matches into historical form.
- Regulation-time scores are kept distinct from extra-time and penalty scores.
- Missing data is not fabricated.
- Historical weather observations are descriptive and are not treated as
  guaranteed pre-kickoff predictive information.
- The 2026/27 provisional layer is kept separate from completed-season training data.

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
├── requirements.txt
├── README.md
└── DATA_SOURCES_AND_LICENSES.md
```

Raw source snapshots, API caches and serialized model binaries are excluded
from this curated public repository.

## Technology

- Python
- Pandas and NumPy
- Scikit-learn
- SciPy
- Matplotlib
- Requests
- Joblib

## Planned Dashboard

A Streamlit application is planned with separate sections for:

- Live match center
- Match prediction
- Team intelligence
- Player analytics
- Stadium and weather analysis
- Historical data explorer

Live scores will require a separately licensed and supported football data provider.
The dashboard is not represented as currently deployed.

## Documentation

See:

- `09_Documentation/PROJECT_OVERVIEW.md`
- `09_Documentation/DATA_ACQUISITION_STRATEGY_v1.0.md`
- `09_Documentation/source_registry_v2.csv`
- `09_Documentation/data_dictionary_v2.csv`
- `06_Model_Evaluation/FINAL_MODEL_EVALUATION_AND_LIMITATIONS.md`
- `08_Research_Report/WEATHER_AND_STADIUM_ANALYSIS_FINAL_REPORT.md`
- `DATA_SOURCES_AND_LICENSES.md`

## Limitations

- Player event analysis is limited to nine StatsBomb UCL finals.
- Weather enrichment covers 428 of 2,122 canonical matches.
- Stadium metadata is incomplete.
- Historical weather is ERA5 reanalysis, not direct stadium sensor measurement.
- The final test set is heavily concentrated in the newer league-phase format.
- Draw prediction remains a significant weakness of the current classifier.
- Live data integration and Streamlit deployment are planned, not completed.

## Research Integrity

This project distinguishes source data, derived datasets, analytical outputs
and model predictions. Source-specific licensing and attribution requirements
apply. See `DATA_SOURCES_AND_LICENSES.md`.

No blanket licence is granted to third-party data or derived materials.
