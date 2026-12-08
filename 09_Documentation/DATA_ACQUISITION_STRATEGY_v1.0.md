# UCL Match Intelligence 2026
## Data Acquisition Strategy v1.0

Status: Strategy decisions documented
Last updated: 2026-12-09

## 1. Project Data Period

- Historical completed seasons: 2010/11-2025/26.
- Current provisional season: 2026/27.
- Current-season records must remain separate from completed historical training data.

## 2. Primary Match Results

- FootballCSV: 2010/11 main competition, Group + Knockout.
- OpenFootball: 2011/12-2025/26 main competition.
- FootballCSV 2011/12-2015/16 is an independent reconciliation source.
- Five-season reconciliation: 625/625 unique matches matched.
- Orientation-adjusted score agreement: 615/615 comparable records.
- Ten records remain non-comparable and require score-format review.

## 3. Current Season

Open-Matchday is a conditional source for 2026/27:
- 90 completed-result rows.
- 54 upcoming fixture rows.
- 270 goal-minute event rows.
- Scorer and event score fields unavailable in the audited file.
- Match-stat fields in the audited results file are entirely missing.

Do not treat missing fields as zero. Review upstream terms before redistribution or commercial use.

## 4. Supplementary Sources

- StatsBomb Open Data: limited supplementary UCL final event and lineup data.
- Open-Meteo: historical hourly weather reanalysis.
- European Football Stadiums: stadium coordinates and metadata.
- UEFA: reference validation only; no bulk extraction permission assumed.

## 5. Data Modelling Rules

- Preserve source-specific IDs and raw records.
- Create canonical IDs and explicit crosswalk tables.
- Preserve raw score strings.
- Separate regulation-time, extra-time and penalty shootout scores.
- Do not count shootout goals as match goals.
- Do not automatically resolve ambiguous team/player/venue identities.
- Preserve missing values.
- Use chronological model evaluation.
- Only use features available before kickoff for pre-match predictions.
- Keep 2026/27 separate from completed-season training data.

## 6. Weather Rules

ERA5 reanalysis is modelled historical weather, not stadium sensor data.
Historical weather can support explanatory analysis. Predictive features must reflect information genuinely available at prediction time to avoid leakage.

## 7. Stadium Rules

Verify historical venue identity, neutral venues, stadium renaming and historical capacity where possible. Current capacity must not be treated as historical capacity without evidence.

## 8. Reproducibility

For every source, record:
- Source URL and access date.
- Repository commit SHA or API request parameters.
- Raw file checksum (SHA-256).
- Licence and attribution.
- Parser version and processing log.
- Missingness and validation results.

## 9. Outstanding Limitations

- Ten non-comparable score records in the 2011/12-2015/16 reconciliation.
- Full-season player statistics are not yet secured.
- 2026/27 match-statistics coverage is incomplete.
- Historical stadium details require verification.
- Weather prediction-time availability needs a suitable forecast archive.

## 10. Acquisition Gate

Bulk acquisition and preprocessing begin only after source terms, coverage, schemas and acquisition methods are documented. Do not redistribute source data unless its terms permit it.
