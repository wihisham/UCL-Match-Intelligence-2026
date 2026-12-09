# UCL Match Intelligence 2026 — Notebook Audit

Audit date: 2026-12-09  
Notebook: `UCL_Match_Intelligence_2026.ipynb`  
Audited branch: `main`  
Notebook blob SHA at audit: `4de3ed78c96639ebf21c876b8108b7d17722f017`  
Verified pre-audit backup branch: `backup/pre-audit-2026-12-09`

## Scope and integrity

- Parsed the GitHub notebook as valid JSON.
- 257 cells: 238 code cells and 19 Markdown cells.
- 347 saved outputs; 22 saved error outputs.
- All code cells have null execution counts in the GitHub copy; this does not establish whether code was or was not run in Colab.
- No notebook source, saved model, or dashboard files were modified during this audit.
- The backup branch points to the pre-audit repository commit and the notebook blob SHA was re-fetched and verified.

## Error inventory

| Cell | Saved error | Preliminary classification |
|---:|---|---|
| 27 | ValueError: Columns must be same length as key | Score parser output-shape issue |
| 47 | HTTP 429 | External GitHub API rate limit |
| 53 | KeyError: reg_home_goals | Expected source-schema field absent |
| 62 | KeyError: fc_ht_home | Expected half-time score field absent |
| 66 | KeyError: home_team_raw | Expected canonical dataset field absent |
| 85 | KeyError: match_date | Feature dataset schema mismatch |
| 110 | Merge key type mismatch (int64/object) | StatsBomb match ID normalization required |
| 130 | KeyError: stadium | Stadium metadata schema mismatch |
| 146–147 | KeyError: kickoff_utc | Weather pipeline timestamp schema mismatch |
| 187 | ValueError converting 'Home Win' to float | Classification label incorrectly treated as numeric |
| 200 | StopIteration | Git setup / empty-result assumption; inspect runtime context |
| 208 | RuntimeError: Commit stopped | Git publication workflow stopped safely |
| 209 | ValueError: verified GitHub email required | Git identity configuration |
| 210 | AssertionError | Git publication validation; inspect preceding cell state |
| 213 | Git push exit status 128 | Git push/auth/repository state issue |
| 214 | RuntimeError: GitHub push unsuccessful | Downstream push failure |
| 215 | SecretNotFoundError: GITHUB_TOKEN | Colab secret not configured |
| 218 | AssertionError: not a git repository | Runtime working directory/repository setup |
| 219 | RuntimeError: remote history differs | Safe push rejection due to divergent history |
| 243 | NameError: DATA_FILE | Generated app code references a variable not defined in generated module scope |
| 254 | AssertionError: feature_builder.py not found | Colab Drive project copy did not contain the expected dashboard source file |

## Priority findings

### P0 — Protect model artifacts and validate deployed parity
Do not retrain or overwrite the four serialized production models during notebook cleanup. Validate file hashes and model feature schema before any release.

### P1 — Canonical schema contract
The source reconciliation, canonical dataset, feature engineering, and weather/stadium audit cells expect inconsistent column names. Establish explicit schema contracts and validate required columns before each stage.

### P1 — Match ID normalization
Normalize StatsBomb match IDs to one documented type before joining appearance tables and event-derived aggregates. Confirm uniqueness and join cardinality.

### P1 — Classification evaluation
Keep categorical match-result labels separate from numeric goal targets. Use classification metrics for result predictions and regression metrics for goals.

### P1 — Weather timestamp contract
Standardize kickoff timestamps to timezone-aware UTC values and verify the source manifest contains the required timestamp column before nearest-hour matching.

### P2 — Reproducible Git publication
Consolidate the multiple Git setup/push cells into one workflow. Do not store tokens in notebook source or outputs. Require explicit branch, clean diff, and remote synchronization checks.

### P2 — Generated dashboard module scope
The generated Streamlit script must define its own data paths and imports. Notebook variables such as DATA_FILE do not automatically exist in the separate app process.

## Important interpretation

Saved output errors are historical notebook records. They are not proof that the corresponding pipeline currently fails. Each item must be re-executed against the current Colab files before being marked as an active defect.

## Next actions

1. Verify the Colab Drive project directory and its relationship to the GitHub repository.
2. Audit actual CSV schemas and required columns without modifying source data.
3. Reproduce the data pipeline in dependency order and fix confirmed active defects.
4. Run leakage-safe feature and evaluation checks.
5. Verify saved model hashes and dashboard compatibility without retraining.
6. Reorganize Markdown and publish the reviewed notebook after validation.
