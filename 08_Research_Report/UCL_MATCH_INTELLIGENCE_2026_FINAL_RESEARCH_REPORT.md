# UCL Match Intelligence 2026
## Final Research Report

**Author:** Washiul Istiak Hisham  
**Affiliation:** Department of Electrical and Electronic Engineering, Bangladesh University of Engineering and Technology (BUET)  
**Project status:** Research prototype and historical analytics platform  
**Report version:** 1.3  
**Evidence cut-off:** 9 December 2026

---

## Abstract

UCL Match Intelligence 2026 is a reproducible data-engineering, historical analytics and machine-learning project built around UEFA Champions League match records. The curated canonical dataset contains 2,122 matches across 16 completed seasons, 2010/11–2025/26. The project combines source reconciliation, canonical match identifiers, exploratory analysis, pre-match team-form features, chronological model evaluation and a Streamlit dashboard. Supplementary work covers event-derived player metrics from nine finals and a separate ERA5 weather/stadium subset.

Four saved estimators are packaged: a Logistic Regression classifier for regulation-time match result, Poisson Regression models for home and away regulation-time goals, and a Dummy Mean baseline for total goals. The chronological test set contains 383 matches. The classifier achieved 0.5457 accuracy, 0.4138 macro F1 and 0.9839 log loss. Home-goal and away-goal MAE were 1.2105 and 1.0334 respectively. The total-goals Dummy Mean baseline achieved MAE 1.5417 and negative R² (-0.0396), indicating that it does not explain match-specific variation.

The results show that historical team-form features contain some predictive signal, but current predictive performance is limited. Draw recognition is particularly weak, goal-model explanatory power is modest, and the evaluation set is concentrated in the post-2024 league-phase format. The project is therefore best understood as a transparent research benchmark and historical analytics prototype, not a reliable live forecasting service. The current Upcoming Fixture Intelligence interface uses historical W/D/L frequencies only as descriptive summaries; it does not estimate the probability of any outcome in a future fixture.

**Keywords:** UEFA Champions League, football analytics, machine learning, chronological validation, Logistic Regression, Poisson Regression, data engineering, ERA5.

---

## 1. Introduction

Football match outcomes are influenced by interacting team, tactical, player, venue and competition factors. Historical match records provide a foundation for analysing competition trends and building pre-match models, but the quality of any conclusion depends on consistent data definitions, temporal validity and transparent evaluation.

The UEFA Champions League also changed its competition structure from 2024/25. The former group stage was replaced by a 36-team league phase in which each team plays eight different opponents, followed by a revised knockout path. This structural break matters when analysing long historical periods: a model trained mostly on the former group-stage format may not generalize equally well to the newer competition environment [1].

UCL Match Intelligence 2026 was developed to create a curated historical match dataset, explore competition patterns, engineer pre-match team-form variables, evaluate baseline predictive models and expose the resulting analysis through a dashboard.

### 1.1 Research objectives

1. Build a canonical, traceable UCL match dataset for completed seasons 2010/11–2025/26.
2. Preserve score semantics, source provenance and match identity during reconciliation.
3. Explore match-result, scoring and season-level patterns.
4. Construct pre-match team-form features using only historical matches available before kickoff.
5. Evaluate match-result and goal-estimation models using chronological partitions.
6. Package existing model artifacts in a reproducible dashboard without silently retraining them.
7. Document supplementary player-event and weather/stadium research without overstating their coverage.

### 1.2 Research questions

- RQ1: What descriptive patterns are visible in the curated UCL match history?
- RQ2: How much predictive signal do historical team-form and venue-specific features provide for regulation-time match outcomes and goals?
- RQ3: How does performance vary across the final test seasons, particularly after the competition-format transition?
- RQ4: What limitations arise from incomplete player, venue and weather coverage?

---

## 2. Data Sources and Coverage

### 2.1 Canonical match dataset

The canonical dataset contains **2,122 matches** across **16 completed seasons (2010/11–2025/26)**. The primary historical results were assembled from FootballCSV and OpenFootball. FootballCSV records for overlapping seasons were also used as an independent reconciliation source. The project acquisition record reports that 625 of 625 unique overlapping matches were matched; 615 of 615 comparable records agreed after adjusting for home/away orientation. Ten records remained non-comparable and were retained for score-format review rather than silently forced into agreement.

The canonical table maintains source-specific identifiers alongside a project-level canonical match ID. It also preserves raw score information and separates regulation-time, extra-time and penalty-shootout score fields. This is important because the principal model targets use regulation-time outcomes; shootout scores must not be counted as ordinary match goals.

The 2026/27 provisional layer is kept separate from the completed-season canonical modelling dataset. The acquisition audit identified incomplete match-statistic coverage in the provisional source, so missing fields are not interpreted as zero.

### 2.2 Model-ready dataset

The model dataset contains 2,122 rows, 48 pre-match predictors and four targets:

- regulation-time match result;
- regulation-time home goals;
- regulation-time away goals;
- regulation-time total goals.

The project overview records a feature-parity audit of 25 sampled matches across 48 features: 1,200 comparisons with zero mismatches. It also records that historical rolling features use prior matches only and that missing early-history aggregates are retained as missing for the saved pipelines' fitted imputers.

### 2.3 Supplementary player-event data

The player analysis uses StatsBomb Open Data for **nine UCL finals (2010–2019)**. The ingestion audit records 34,825 parsed event records and 334 lineup player-match records. Penalty-shootout shots and goals are excluded from the derived player metrics. No 360 data was found in the audited sample.

This dataset is a limited final-match sample. It is not full-season UCL player coverage and should not be used to claim complete player rankings or career totals. StatsBomb requests attribution to StatsBomb and use of its logo when publishing analysis based on the open data [2].

### 2.4 Weather and stadium subset

The separate weather/stadium research subset contains **428 matches**, **49 stadiums** and **12 seasons (2010/11–2021/22)**, representing 20.17% of the canonical match dataset. Weather variables are based on ERA5 hourly reanalysis. These are gridded reanalysis estimates, not measurements from sensors inside each stadium. The nearest hourly observation was within 30 minutes of kickoff for all 428 records, but it was not consistently before kickoff. Accordingly, this subset is descriptive and is excluded from the current pre-match prediction models. ERA5 product documentation describes its hourly atmospheric variables and data characteristics [3].

![Weather variable correlation matrix](../assets/figures/notebook/23_weather_correlation_matrix.png)

*Figure 1. Pearson correlations among the eight weather variables in the 428-match descriptive subset. Correlation does not establish causality.*

![Weather data coverage](../assets/figures/weather_coverage.svg)

*Figure 5. Weather-enriched and non-enriched matches within the canonical dataset.*

### 2.5 Data governance

The project preserves missingness, source identifiers and raw score strings. Source-specific licensing and attribution requirements differ. The repository's `DATA_SOURCES_AND_LICENSES.md` is the controlling project note for redistribution cautions. In particular, StatsBomb attribution requirements, Open-Meteo CC BY 4.0 attribution, and ODbL obligations for the stadium database must be respected. The presence of derived files in the repository does not grant a blanket licence to third-party source data.

---

## 3. Data Processing and Quality Assurance

The data workflow follows these stages:

1. Source acquisition and provenance logging.
2. Source-specific parsing and schema inspection.
3. Match identity normalization and canonical ID assignment.
4. Cross-source reconciliation and score-orientation checks.
5. Regulation-time / extra-time / shootout score separation.
6. Duplicate, missingness and consistency audits.
7. Exploratory analysis.
8. Pre-match feature engineering.
9. Chronological train/validation/test partitioning.
10. Model fitting, selection and final test evaluation.
11. Model serialization and dashboard packaging.

The repository includes parsing audits, source reconciliation summaries, canonical data, feature datasets, EDA outputs, evaluation metrics and documentation. The notebook audit also records historical execution errors. Those saved notebook errors are historical records and are not automatically evidence of active failures in the current dashboard or data pipeline.

### 3.1 Temporal integrity

For each fixture, team-form features are intended to use only completed matches dated before the fixture date. Same-date matches are kept together during the chronological partitioning process to avoid splitting simultaneous fixtures across data partitions. The current dashboard feature builder applies a strict less-than cutoff on match date.

The current feature set is based on UCL history only. It does not include domestic-league form, confirmed lineups, injuries, transfers, live market information or live match events.

---

## 4. Exploratory Data Analysis

### 4.1 Overall scoring and results

Across 2,122 matches, the EDA summary records **6,413 regulation-time goals**, equivalent to **3.02 goals per match**. Average home goals were **1.71** and average away goals were **1.31**.

| Result | Matches | Share |
|---|---:|---:|
| Home win | 1,017 | 47.93% |
| Draw | 432 | 20.36% |
| Away win | 673 | 31.72% |
| **Total** | **2,122** | **100%** |

The average home-goal advantage was approximately 0.396 goals per match. Home teams scored more than away teams in 47.93% of matches, while 20.36% ended with equal regulation-time goals.

### 4.2 Total-goal distribution

The most frequent total-goal outcomes were two goals (490 matches; 23.09%) and three goals (475 matches; 22.38%). Four-goal matches accounted for 350 matches (16.49%). Matches with zero or one goal together accounted for 407 matches (19.18%). Very high-scoring matches were uncommon in the dataset.

![Historical match outcome distribution](../assets/figures/notebook/03_match_result_distribution.png)

*Figure 2. Regulation-time result distribution across the 2,122-match canonical dataset, exported from the original notebook output.*

![UCL scoreline frequency matrix](../assets/figures/notebook/09_ucl_scoreline_frequency_matrix.png)

*Figure 3. Frequency of regulation-time scorelines in the historical match sample.*

### 4.3 Season trends

![Matches by season](../assets/figures/notebook/01_matches_by_season.png)

*Figure 4. Match counts by completed season in the canonical dataset.*

![Average goals per match by season](../assets/figures/notebook/02_average_goals_by_season.png)

*Figure 5. Average regulation-time goals per match by season.*

Average goals per match varied across seasons. The EDA table records 2.84 goals per match in 2010/11, 3.21 in 2017/18, 3.21 in 2019/20, 3.27 in 2024/25 and 3.44 in 2025/26. These differences are descriptive and should not be interpreted as causal effects of competition format. Changes in the number and type of matches, source coverage, and season composition may influence comparisons.

The newer league-phase seasons also contain 189 matches each in the curated table, compared with 125 matches in most earlier seasons. The change in tournament structure is a material distribution shift and a key consideration for model interpretation.

---

## 5. Feature Engineering

The model uses **48 pre-match predictors**. These include:

- season and elapsed-season indicators;
- competition-format indicators;
- total historical UCL appearances for each side;
- last-five-match counts and aggregated performance;
- last-five points, wins, draws and losses;
- last-five goals for, goals against and goal difference;
- cumulative points and cumulative goal difference;
- home-side home-venue history;
- away-side away-venue history.

Recent-form summaries are constructed from each team's latest available UCL matches before the fixture cutoff. Venue-specific summaries are restricted to matches in the relevant home or away role. The same 48-feature order is stored in model metadata and the dashboard registry.

The dashboard predictor constructs features from the canonical history at inference time and sends the ordered row to the saved estimators. The season-opening date is supplied as an input because the `season_elapsed_days` feature depends on the first UCL match date of the season. The selected fixture date must be after that anchor.

---

## 6. Experimental Design and Models

### 6.1 Chronological partitioning

The 2,122-match modelling dataset was partitioned chronologically:

| Partition | Matches | Share |
|---|---:|---:|
| Training | 1,464 | 68.99% |
| Validation | 275 | 12.96% |
| Test | 383 | 18.05% |
| **Total** | **2,122** | **100%** |

The final test set was reserved from model fitting and model selection according to the model metadata. The split strategy is preferable to random splitting for this temporal prediction task because it tests performance on later matches rather than mixing future and past records.

![Chronological data partition](../assets/figures/chronological_split.svg)

*Figure 6. Chronological train, validation and test partition sizes.*

### 6.2 Selected estimators

**Match result — Logistic Regression (C=10).** A regularized multiclass Logistic Regression pipeline produces probabilities for home win, draw and away win. Logistic Regression is a linear probabilistic classification method; the scikit-learn implementation applies regularization by default [4].

**Home goals — scaled Poisson Regression.** A Poisson generalized linear model estimates regulation-time home goals. The fitted pipeline includes feature scaling. Poisson regression uses a log link and is designed for non-negative count outcomes [5].

**Away goals — scaled Poisson Regression.** A separate fitted Poisson pipeline estimates regulation-time away goals.

**Total goals — Dummy Mean.** The selected total-goals estimator is a simple mean baseline. It returns a constant training-set mean rather than a fixture-specific learned estimate. It is retained for baseline transparency and must not be presented as a meaningful match-specific forecast. Scikit-learn describes DummyRegressor as a simple baseline estimator [6].

### 6.3 Evaluation metrics

Classification is assessed with accuracy, macro F1 and log loss. Accuracy reports the proportion of correctly classified matches; macro F1 gives equal weight to each class and therefore exposes poor performance on minority classes; log loss evaluates the probabilistic predictions.

Goal estimates are assessed with mean absolute error (MAE), root mean squared error (RMSE) and coefficient of determination (R²). Lower MAE and RMSE are better. R² near zero indicates limited explanatory performance relative to a mean-based reference; negative R² indicates performance worse than predicting the test-set mean.

---

## 7. Results

### 7.1 Final chronological test performance

| Task | Model | Metric | Test result |
|---|---|---|---:|
| Match result | Logistic Regression C=10 | Accuracy | 0.5457 |
| Match result | Logistic Regression C=10 | Macro F1 | 0.4138 |
| Match result | Logistic Regression C=10 | Log loss | 0.9839 |
| Home goals | Scaled Poisson | MAE | 1.2105 |
| Home goals | Scaled Poisson | RMSE | 1.5502 |
| Home goals | Scaled Poisson | R² | 0.0478 |
| Away goals | Scaled Poisson | MAE | 1.0334 |
| Away goals | Scaled Poisson | RMSE | 1.3253 |
| Away goals | Scaled Poisson | R² | 0.0960 |
| Total goals | Dummy Mean | MAE | 1.5417 |
| Total goals | Dummy Mean | RMSE | 2.0004 |
| Total goals | Dummy Mean | R² | -0.0396 |

### 7.2 Match-result interpretation

The classifier achieved 54.57% accuracy on the chronological test set. Macro F1 of 0.4138 indicates that performance is not balanced across all three result classes. The evaluation report records that only 3 of 61 test draws were correctly classified, corresponding to a draw F1 of 0.07. Home-win F1 was 0.66 and away-win F1 was 0.51.

The validation macro F1 was 0.4779, so performance declined on the final test set. The result model therefore has a meaningful weakness in draw recognition and should not be described as a high-accuracy match predictor.

![Class-wise F1 scores](../assets/figures/classwise_f1.svg)

*Figure 7. Test-set F1 by outcome class. Draw recognition is substantially weaker than home-win and away-win classification.*

### 7.3 Goal-estimation interpretation

The home-goal Poisson model achieved MAE 1.2105 and R² 0.0478. The away-goal model achieved MAE 1.0334 and R² 0.0960. These R² values indicate limited explanatory power, even though the goal models produce non-negative expected-goal estimates.

The total-goals Dummy Mean model achieved negative test R² (-0.0396). This is evidence that the baseline does not explain match-specific total-goal variation and should remain clearly labelled as a baseline rather than a learned forecasting model.

![Goal estimation test MAE](../assets/figures/goal_model_mae.svg)

*Figure 8. Mean absolute error for the two Poisson goal models and the total-goals Dummy Mean baseline. Lower values indicate smaller absolute errors; the baseline is not match-specific.*

### 7.4 Season-wise test results

| Season | Test matches | Accuracy | Macro F1 |
|---|---:|---:|---:|
| 2023/24 | 5 | 0.8000 | 0.6000 |
| 2024/25 | 189 | 0.5132 | 0.3804 |
| 2025/26 | 189 | 0.5714 | 0.4413 |

The 2023/24 result is based on only five matches and is not statistically representative. The two newer-format seasons account for 378 of the 383 test matches. Performance in these seasons is therefore the more relevant description of the current test result. The results do not establish robust generalization to future seasons.

---

## 8. Dashboard and Research Software

The Streamlit dashboard includes:

- Overview and historical match summaries;
- Upcoming Fixture Intelligence for manually entered future fixtures, using retrospective team and venue records;
- Team Intelligence with historical performance and head-to-head views;
- Player Analytics for the nine-final StatsBomb sample;
- Weather & Stadium coverage and methodology notes;
- Data Explorer with filters and CSV export;
- Live Match Center, intentionally disabled until a verified provider and permitted data access are established.

The previous historical Match Predictor workflow is no longer the dashboard's upcoming-fixture interface. The current Upcoming Fixture Intelligence page accepts a manually selected future date and two teams, then compares their completed UCL records using canonical matches dated strictly before the selected fixture date. It presents retrospective overall W/D/L counts, recent UCL form, role-specific home/away records and historical head-to-head evidence. Any percentages derived from these historical counts would be descriptive sample frequencies only. They are not calibrated estimates or probabilities for the upcoming match, and the page does not output a predicted winner, upcoming W/D/L probabilities or a score forecast. The saved Logistic Regression and Poisson artifacts remain part of the historical research and retrospective model evaluation archive; they are not used to generate upcoming-fixture predictions.

The final release pass corrected machine-specific Google Drive paths in the reusable model registry and hardened the model loader to resolve artifacts relative to the dashboard's local `models` directory. It also validates registered feature counts and feature order when estimator metadata is available. The saved model artifacts were not retrained or replaced during this documentation and dashboard polish pass.

GitHub Actions run #26 completed successfully on 9 December 2026: **4 tests passed in 3.69 seconds** on Python 3.12. The final predictor test also checks that both goal estimates and the explicitly labelled total-goals baseline are present and non-negative. This verifies the current automated test suite and Streamlit AppTest paths. It does not certify the hosted Streamlit rebuild or every real-browser interaction; those checks remain separate release tasks.

---

## 9. Limitations and Threats to Validity

1. **Weak draw recognition:** only 3 of 61 test draws were correctly classified in the recorded evaluation. Consequently, the archived classifier is not exposed as an upcoming-fixture probability service.
2. **Temporal distribution shift:** nearly the entire test set belongs to the newer league-phase format, while the earlier training history is dominated by the former format.
3. **Limited model signal:** goal-model R² values are low; the total-goals baseline has negative R².
4. **Restricted feature coverage:** domestic form, lineups, injuries, transfers and live events are absent.
5. **Incomplete metadata:** stage, round, kickoff time and half-time fields are not consistently complete in the historical sources.
6. **Player coverage:** the player-event dataset contains nine finals, not full-season coverage.
7. **Weather coverage:** the ERA5 subset covers 428 matches and is not consistently pre-kickoff; it is excluded from prediction.
8. **Venue metadata:** stadium capacity and historical venue identity remain incomplete in some cases.
9. **Calibration:** probability calibration and decision-curve utility have not been established. Historical W/D/L counts displayed for team comparison are observed records; percentages derived from them would be descriptive frequencies, not calibrated model probabilities.
10. **External validity:** retrospective results on the available test period do not guarantee performance on future seasons.
11. **Source rights:** licensing and attribution obligations differ across upstream sources and require review before redistribution.
12. **Deployment verification:** a successful source commit is not equivalent to a verified live application release.

---

## 10. Conclusions

The project delivers a curated historical UCL match dataset, a documented feature-engineering pipeline, a chronological evaluation design, saved model artifacts and a multi-module analytics dashboard. The descriptive analysis identifies a home-goal advantage in the historical sample and an average of approximately 3.02 regulation-time goals per match.

The machine-learning results are more cautious. Logistic Regression provides a measurable but limited classification benchmark, with poor draw recognition. Poisson models provide modest goal-estimation signal. The total-goals Dummy Mean baseline does not provide match-specific predictive value. These findings are important because they prevent the dashboard from presenting weak models as highly reliable.

The current project is a useful research prototype and reproducible analytical foundation. Its upcoming-fixture interface is a historical comparison tool, not a forecasting system. Retrospective W/D/L counts summarize past outcomes; percentages derived from them would be historical frequencies and must not be interpreted as future-match probabilities. The saved predictive estimators are retained for research evaluation only; the project does not expose upcoming winner, W/D/L-probability or score forecasts. Future work should prioritize stronger temporal validation, format-aware evaluation, improved draw modelling, probability calibration, additional pre-match covariates with verified availability, and broader player and venue coverage.

---

## 11. Future Research

1. **Format-aware modelling:** compare pre-2024 group-stage and post-2024 league-phase performance, with sufficient samples for each.
2. **Draw modelling:** evaluate class-weighting, calibrated probabilistic models and count-based scoreline approaches without using the test set for tuning.
3. **Scoreline modelling:** model home and away goal distributions jointly or compare Poisson, negative-binomial and other count models under a fixed chronological protocol.
4. **Probability calibration:** report reliability diagrams, Brier score and classwise calibration on an untouched temporal holdout.
5. **Feature enrichment:** add verified domestic form, rest days, injuries and lineups only where timestamped pre-kickoff availability can be established.
6. **Weather research:** acquire forecast-archive or genuinely pre-kickoff weather data before evaluating predictive value.
7. **Player research:** expand event and lineup coverage beyond finals and document competition-season completeness.
8. **Robustness:** evaluate performance by season, stage, team-strength strata and competition format, with confidence intervals.
9. **Reproducibility:** add automated data-contract tests, model-artifact hash checks, dependency locks and deployment smoke tests.

---

## 12. Reproducibility and Artifact Map

| Research component | Repository location |
|---|---|
| Data acquisition decisions | `09_Documentation/DATA_ACQUISITION_STRATEGY_v1.0.md` |
| Canonical match dataset | `02_Processed_Data/Canonical_v4/` |
| Exploratory analysis | `03_Exploratory_Analysis/` |
| Model-ready features | `04_Feature_Engineering/` |
| Saved model metadata | `05_ML_Models/serialized_models/` |
| Final evaluation | `06_Model_Evaluation/FINAL_MODEL_EVALUATION_AND_LIMITATIONS.md` |
| Original notebook figures | `assets/figures/notebook/` (29 embedded PNG outputs) |\n| Weather/stadium report | `08_Research_Report/WEATHER_AND_STADIUM_ANALYSIS_FINAL_REPORT.md` |
| Player-data audit | `09_Documentation/STATSBOMB_PLAYER_DATA_INGESTION_AUDIT_2026-12-09.md` |
| Dashboard source and artifacts | `10_Streamlit_Dashboard/` |
| Source rights and attribution | `DATA_SOURCES_AND_LICENSES.md` |

The saved estimator metadata records scikit-learn 1.6.1 and joblib 1.6.0. Reproduction should use the declared project dependencies and verify the exact dataset and model artifact versions. Model binaries must not be retrained or replaced as part of a documentation-only release.

---

## References

1. UEFA. *2024/25 Champions League: Teams, format, dates, draws, final.* https://www.uefa.com/uefachampionsleague/news/0290-1bae124dbd1a-4a9fc08cd25c-1000/
2. Hudl / StatsBomb. *StatsBomb Open Data — repository and attribution terms.* https://github.com/hudl/open-data
3. ECMWF / Copernicus Climate Change Service. *ERA5 hourly time-series data on single levels: Product User Guide.* https://confluence.ecmwf.int/pages/viewpage.action?pageId=514296174
4. scikit-learn. *LogisticRegression API reference.* https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html
5. scikit-learn. *PoissonRegressor API reference.* https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.PoissonRegressor.html
6. scikit-learn. *DummyRegressor API reference.* https://scikit-learn.org/stable/modules/generated/sklearn.dummy.DummyRegressor.html
7. UCL Match Intelligence 2026. *Project data acquisition strategy, evaluation artifacts, notebook audit and source licensing register.* See the linked repository artifacts listed in Section 12.

---

## Research Integrity Statement

All numerical results in this report are transcribed from the project's committed evaluation and EDA artifacts available at the stated evidence cut-off. The dashboard description reflects the current Upcoming Fixture Intelligence design: retrospective W/D/L frequencies are descriptive only, and no upcoming-match outcome probabilities are produced. The prior historical model metrics remain reported solely as retrospective research results. A successful source-level QA run does not mean the entire research notebook or hosted dashboard was freshly re-executed. Hosted rebuild and real-browser checks remain separately identified in the final release audit. No missing data, model metric or external validation result has been fabricated.
