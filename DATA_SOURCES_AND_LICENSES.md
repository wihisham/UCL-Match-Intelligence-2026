# Data Sources, Licensing and Attribution

## Purpose

This document records the known provenance and licensing considerations for
the UCL Match Intelligence 2026 project.

Licensing applies at the source and artifact level. The presence of a source
in this research repository does not mean that all associated data may be
redistributed without restriction.

## Source Register

| Source | Project use | Known terms / status |
|---|---|---|
| FootballCSV | Historical match results and reconciliation | CC0-1.0, as recorded in project source research |
| OpenFootball | Historical match results | CC0-1.0, as recorded in project source research |
| Open-Matchday | Provisional 2026/27 layer | Conditional; provider terms apply |
| StatsBomb Open Data | Event and lineup data for nine UCL finals | Attribution and logo requirements apply |
| Open-Meteo ERA5 | Historical hourly weather reanalysis | CC BY 4.0 |
| European Football Stadiums dataset | Supplementary stadium metadata | ODbL 1.0; attribution and share-alike obligations apply |
| CharlieGnomo/champions_uefa_data | Supplementary venue matching | Underlying data rights require further verification |
| UEFA | Official reference and verification | Reference use; no general redistribution permission assumed |
| OpenPlay | Not used | Excluded from project source selection |

Consult `09_Documentation/source_registry_v2.csv` and
`09_Documentation/DATA_ACQUISITION_STRATEGY_v1.0.md` for project-specific
source decisions and acquisition details.

## Attribution Notes

### FootballCSV and OpenFootball

The project records these sources as CC0-1.0. Preserve source provenance
and original identifiers in derived research records.

### StatsBomb Open Data

StatsBomb data is used only for nine UCL finals in the player event analysis.
The project must retain the attribution and logo requirements specified by
StatsBomb's current Open Data terms when publishing relevant outputs.

The player analysis must not be presented as complete UCL season or career
statistics.

### Open-Meteo

Historical weather data uses Open-Meteo ERA5 hourly reanalysis.

Attribution: Weather data provided by Open-Meteo
https://open-meteo.com/

Licence: Creative Commons Attribution 4.0 International (CC BY 4.0)
https://creativecommons.org/licenses/by/4.0/

The weather values are reanalysis estimates, not direct stadium sensor readings.
The weather-enriched subset contains 428 matches.

### European Football Stadiums dataset

The source is recorded as Open Database License (ODbL) 1.0.
Attribution and share-alike obligations must be respected for applicable
database-derived material.

The original stadium database is excluded from this curated repository.
Review the source's attribution requirements before redistributing any
database-derived extract.

### CharlieGnomo/champions_uefa_data

This source was used as supplementary venue evidence for a limited subset.
Although an Apache-2.0 declaration was identified, the underlying rights
to the included third-party data have not been fully verified.

Do not treat that declaration as blanket permission to redistribute
underlying third-party datasets.

### Open-Matchday

The 2026/27 provisional source is conditional and subject to provider terms.
Do not redistribute its raw data unless the applicable terms explicitly permit it.

## Repository Redistribution Policy

- Raw source snapshots and API caches are excluded.
- Serialized model binaries are excluded.
- No third-party source is relicensed by this project.
- Derived outputs retain relevant source provenance.
- Users must independently review source terms before reusing or redistributing
  source-derived material.
- This document is a project record, not legal advice.

## Project Code and Project Materials

No blanket MIT or other open-source licence is granted by this repository
at this stage. A future code release may define a separate licence for
original project code, without overriding third-party data terms.

## Review Status

This document records the licensing information identified during project
development. Source terms can change. Verify the current terms of each provider
before external redistribution or commercial use.
