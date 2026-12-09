# Data Schema and Reproducibility Audit — 2026-12-09

## Scope
Read-only inspection of current `main` repository CSVs, model registry, dashboard feature builder, data loader, prediction engine, model loader, and Match Predictor page. No Colab runtime was executed. No notebook, dataset, model, or dashboard source was modified.

## Dataset inventory
| Dataset | Rows | Columns | Unique IDs | Date range |
|---|---:|---:|---:|---|
| Canonical V4 | 2,122 | 33 | 2,122 | 2010-09-14 to 2026-05-30 |
| Pre-match base V1 | 2,122 | 38 | 2,122 | 2010-09-14 to 2026-05-30 |
| Model dataset V2 | 2,122 | 59 | 2,122 | 2010-09-14 to 2026-05-30 |
| Expanded pre-match features V2 | 2,122 | 90 | 2,122 | 2010-09-14 to 2026-05-30 |

Canonical V4 covers 16 seasons, 2010-11 through 2025-26. It does not contain a 2026-27 match-data season. Future fixture prediction support in the dashboard is not equivalent to a populated 2026-27 historical/provisional dataset.

Canonical V4 flags inspected: missing date 0; missing regulation score 0; missing team ID 0; same-team errors 0; duplicate-source-ID flags 0. Canonical IDs are unique and their sets match across the canonical, model, and expanded feature datasets.

## Model feature contract and target integrity
The model dataset contains exactly 48 predictor columns and four targets: `target_home_goals`, `target_away_goals`, `target_total_goals`, and `target_match_result`. The dashboard model registry declares 48 features for each of the four saved models; the declared feature set matches the 48 predictor columns.

Across 2,122 rows:
- Match-result labels recomputed from home/away goals: 0 mismatches.
- Total-goals target versus home + away goals: 0 mismatches.
- Negative goal targets: 0 rows.

These are structural and target-integrity checks, not evidence of predictive accuracy or complete leakage-free validation.

## Missing values
Seven recent-form aggregate metrics have structured missing values where teams lack sufficient prior UCL history:
- Home overall last-five metrics: 72 missing values per metric.
- Away overall last-five metrics: 69 per metric.
- Home venue-specific last-five metrics: 141 per metric.
- Away venue-specific last-five metrics: 141 per metric.

Do not replace these with arbitrary zeros. The saved artifacts are Pipelines; confirm their fitted imputers and policies in Colab without refitting. The dashboard feature builder can return NaNs when no prior matches exist, and the Match Predictor page passes the row to the fitted Pipeline. By contrast, `utils/prediction_engine.py` rejects any null input before prediction. This helper is stricter than the live page path; test both paths before changing behavior.

## Temporal and leakage safeguards
Positive evidence:
- The dashboard feature builder filters canonical history to dates strictly earlier than the requested fixture date.
- Team features use historical UCL matches only.
- The model dataset separates targets from the 48 predictors.
- Model feature order is explicitly recorded in the registry.

Remaining risks:
- The expanded 90-column dataset contains targets and raw full-time score fields alongside engineered features. Never train by passing the entire expanded frame as predictors.
- Date-only filtering excludes all matches on the same calendar day, even where an earlier kickoff might be known. This is conservative; do not relax without reliable timezone-aware kickoff times.
- Independently recompute sampled historical team features in Colab to verify chronology and no leakage.
- The dashboard's season anchor should be the actual first UCL match date; the default is only a convenience.

## Dashboard and model artifact layout
All four deployable model files are present in `10_Streamlit_Dashboard/models/`: match-result Logistic Regression, home-goals Poisson, away-goals Poisson, and total-goals Dummy Mean. Canonical and model datasets are present under `10_Streamlit_Dashboard/data/`.

Path inconsistency:
- Historical notebook cells refer to `05_ML_Models/serialized_models/`.
- Deployable model binaries are in `10_Streamlit_Dashboard/models/`.
- `model_registry.json` records absolute Colab Drive paths under `/content/drive/MyDrive/...`.
- `utils/model_loader.py` reads those registry paths, while the working Match Predictor page loads models using dashboard-relative paths.

The working Match Predictor page does not depend on the absolute Colab paths in the registry. The helper model loader may not be portable to Streamlit Cloud if invoked. Check imports/usages before any fix; preserve all model binaries.

## Reassessment of saved notebook errors
Several errors likely reflect stale notebook cells, old data paths, or source-schema assumptions rather than corruption in current V4/V2 datasets:
- `reg_home_goals` and `fc_ht_home`: old Parsing V1 schema versus later canonical schema.
- `home_team_raw`: current canonical uses `home_team` / `home_team_canonical`.
- `match_date`: current Model Dataset V2 contains this field; error arose from an older V1 path.
- `stadium`: external venue source needs explicit header mapping.
- `kickoff_utc`: weather manifest schema still needs direct inspection.
- StatsBomb `match_id`: dtype normalization and join cardinality need separate source-level audit.
- Converting `Home Win` to float: classification/regression branches must remain separate.
- GitHub errors: old Colab Git publication failures; do not bypass divergence checks.
- `DATA_FILE` and `feature_builder.py`: notebook execution-order / Colab filesystem setup issues; the current dashboard feature-builder source exists in GitHub.

## Next batch
1. In Colab, confirm Drive paths and compare active dataset headers, hashes, and row counts with GitHub.
2. Run required-column, dtype, uniqueness, target-integrity, and missingness checks.
3. Independently recompute sampled historical features using strict chronological cutoffs.
4. Inspect fitted preprocessing steps in the four saved models without refitting.
5. Run saved-artifact smoke tests only.
6. Confirm whether auxiliary dashboard helpers are imported by live pages; align paths and null behavior only if they are used.
7. Replace stale notebook paths/schema assumptions, consolidate Git publication cells, add section Markdown, and execute the notebook in order.
8. Record a fresh run status only after a full Colab execution.

## Conclusion
The committed Canonical V4 and Model Dataset V2 are structurally aligned: 2,122 unique matches, 48 predictors, four targets, and no target-integrity mismatches detected. Priority work is chronological feature recomputation, current-versus-historical path clarification, and consistency between auxiliary dashboard helpers and the working Match Predictor page. No model was retrained or modified. No Colab code was run during this repository-side audit.
