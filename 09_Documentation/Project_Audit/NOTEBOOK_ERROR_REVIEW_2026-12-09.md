# Notebook Error Review — 2026-12-09

## Scope
Read-only review of the saved outputs in `UCL_Match_Intelligence_2026.ipynb` on `main`.
The notebook has 257 cells, 238 code cells, 19 Markdown cells, and 22 saved error outputs.
All code-cell execution counts in the GitHub copy are null; saved outputs are historical evidence, not proof of the current Colab runtime state.

## Error inventory and assessment

| Cell (zero-based) | Saved error | Assessment |
|---:|---|---|
| 26 | ValueError: Columns must be same length as key | Parsing/reconciliation implementation defect. Inspect parser output schema before rerunning. |
| 46 | HTTP 429 from GitHub API | External rate-limit failure. Prefer codeload/raw snapshots and cached manifests; retry only after cooldown. |
| 52 | KeyError: reg_home_goals | Schema mismatch between parser output and reconciliation code. Later cells use source-specific names such as fc_home_goals/of_home_goals. |
| 61 | KeyError: fc_ht_home | Half-time score field was not present under the expected name. Must validate upstream standardized-score schema. |
| 65 | KeyError: home_team_raw | Canonical V2 uses home_team/away_team rather than the raw-name fields expected by this audit cell. |
| 84 | KeyError: match_date | Feature dataset schema/path did not match the audit cell's expected date column. Validate actual CSV headers before rerun. |
| 109 | ValueError: merge on int64 and object match_id | StatsBomb join-key dtype mismatch. Normalize both keys consistently before merge; validate nulls and cardinality. |
| 129 | KeyError: stadium | External venue source schema did not expose the expected stadium field. Inspect actual source headers and map explicitly. |
| 145–146 | KeyError: kickoff_utc | Weather manifest lacked the expected timestamp field. Inspect manifest columns and map the actual kickoff field; do not fabricate timestamps. |
| 186 | ValueError converting 'Home Win' to float | Model serialization/training cell mixed classification labels with numeric regression handling. Keep classification and regression pipelines separate. |
| 199 | StopIteration | Allowlist path-column detection found no supported column name. Later inspection at cell 200 shows a 'file' column, so the detector should support it. |
| 207 | RuntimeError: Commit stopped | Deliberate safety stop after staged-file validation failed. Inspect allowlist/staging state rather than bypassing assertion. |
| 208 | ValueError: verified GitHub email placeholder | Setup cell intentionally stopped because placeholder email was not replaced. |
| 209 | AssertionError | Commit verification assertion failed in the original attempt; a later verification cell reported 58 expected and 58 committed files. |
| 212–214 | Git push/authentication/secret errors | Colab Git publication workflow failed. Later cells show token availability, but a push attempt still failed authentication. Do not store tokens in notebook source/output. |
| 217 | AssertionError: not a git repository | Command ran outside the initialized repository directory. |
| 218 | RuntimeError: remote history differs | Safe push guard correctly stopped a non-fast-forward/unrelated-history push. Preserve this guard. |
| 242 | NameError: DATA_FILE not defined | Cell execution-order/state dependency. Define the variable in the same setup cell or derive it from a verified path. |
| 253 | AssertionError: feature_builder.py not found | Path/import setup failure in the temporary Colab predictor. The next cell downloads and imports the module from GitHub, indicating a recovery attempt. |

## Recovery evidence and cautions

- Cell 200 inspected the allowlist and showed its path column is named `file`; this explains the earlier `StopIteration` detector failure.
- Cell 209's output records a successful commit with 58 files and a subsequent verification pass in cell 210. This is local Colab Git history evidence, not proof that the push reached GitHub.
- The saved push output records authentication failure and unrelated remote history. The safe-stop behavior should remain.
- Cell 254 downloads `feature_builder.py` from the repository and reports successful import. The earlier missing-file error is therefore a recoverable setup issue, not evidence that the repository file is absent.
- Saved model smoke-test output in the notebook reports reload success for the four saved artifacts. This audit does not load, modify, or retrain those artifacts.
- Some weather and venue errors may reflect older intermediate schemas. Rebuild neither dataset until the current source manifests and column lists are audited.

## Recommended remediation order

1. Establish canonical schemas for parsed matches, canonical matches, features, StatsBomb joins, venue metadata, and weather manifests.
2. Add explicit required-column and dtype checks before every merge or transformation.
3. Separate classification and regression serialization/evaluation paths.
4. Make notebook cells self-contained with deterministic setup and paths.
5. Replace ad-hoc Git push cells with one guarded publication procedure; never weaken history checks.
6. Rerun only after data inputs and source snapshots are verified. Preserve all existing model files unchanged.

## Preservation
This report is stored on branch `backup/pre-audit-2026-12-09`.
The original notebook blob on that branch matches the pre-audit `main` notebook blob SHA:
`4de3ed78c96639ebf21c876b8108b7d17722f017`.
No notebook code, outputs, datasets, or model artifacts were changed by this review.
