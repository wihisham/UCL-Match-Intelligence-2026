# UCL MATCH INTELLIGENCE 2026
# WEATHER AND STADIUM ANALYSIS — FINAL REPORT

**Project:** UCL Match Intelligence 2026\
**Analysis Module:** Stadium and Historical Weather Intelligence\
**Report Version:** 1.1\
**Analysis Status:** Completed\
**Primary Weather Dataset:** 428 UEFA Champions League Matches\
**Coverage Period:** 2010/11–2021/22\

---

# 1. EXECUTIVE SUMMARY

The Stadium and Weather Analysis module was developed to enrich
the UEFA Champions League historical match dataset with stadium
location and historical weather information.

The analysis integrated verified venue coordinates with
historical weather observations from the Open-Meteo Historical
Weather API.

A total of 428 matches were successfully enriched with weather
information, representing 20.17% of the 2,122-match canonical
dataset.

The weather dataset covers 49 unique stadiums and 12 seasons,
from 2010/11 through 2021/22.

The module included:

- Stadium metadata acquisition and validation
- Stadium-to-match identity verification
- Geographic coordinate validation
- Historical weather API acquisition
- Weather-to-match timestamp alignment
- Weather integration with canonical match records
- Descriptive weather analysis
- Weather quality and extreme-value auditing
- Distribution and correlation analysis

All 428 weather-linked matches passed the final structural
quality checks. No duplicate match IDs, missing weather values,
or invalid coordinates were detected.

The weather data is retained as a descriptive research resource.
It is not used in the existing pre-match prediction models
because some observations occur after kickoff and historical
weather coverage is incomplete.

---

# 2. DATA SOURCES

## 2.1 Canonical Football Match Dataset

The weather integration uses the project's authoritative
canonical match dataset:

`ucl_canonical_matches_2010_2026.csv`

Dataset overview:

| Attribute | Value |
|---|---:|
| Total matches | 2,122 |
| Seasons | 2010/11–2025/26 |
| Unique match IDs | 2,122 |
| Missing match dates | 0 |

The canonical match ID was used as the primary integration key.

Regulation-time goals were retained separately from
after-extra-time and penalty-shootout scores.

## 2.2 Stadium Metadata

Primary supplementary stadium source:

European Football Stadiums dataset

Source:
https://drawonamap.com/datasets/european-football-stadiums/

Dataset snapshot: 14 September 2026.

| Attribute | Value |
|---|---:|
| Stadium records | 4,564 |
| Dataset format | GeoJSON |
| Coordinate system | WGS84 |
| Duplicate OSM IDs | 0 |

The source provides stadium names, geographic coordinates,
OSM identifiers and supplementary metadata.

Its capacity and other descriptive fields are incomplete.
Only 238 of 4,564 records contained capacity information.

The dataset is licensed under ODbL 1.0.
Attribution and applicable share-alike requirements must be
observed when redistributing derived databases.

## 2.3 Supplementary Stadium and Match Dataset

Source:
https://github.com/CharlieGnomo/champions_uefa_data

The supplementary dataset contained 7,839 match records
and 588 stadium records.

After canonical match and stadium identity reconciliation,
428 exact match-to-venue records were retained.

| Attribute | Value |
|---|---:|
| Canonical matches | 2,122 |
| Venue-linked matches | 428 |
| Unique stadiums | 49 |
| Weather coverage | 20.17% |

The supplementary venue data covers 2010/11–2021/22.
No verified venue-weather matches were available from this
source for 2022/23–2025/26.

The repository's software licence does not automatically
establish unrestricted redistribution rights for its underlying
data. Data rights should be checked separately.

## 2.4 Historical Weather Source

Source:
https://open-meteo.com/en/docs/historical-weather-api

Historical weather was acquired using the ERA5 archive.

ERA5 is a meteorological reanalysis product. Its values are
model-based estimates and should not be interpreted as direct
stadium sensor measurements.

The analysis used the following variables:

| Variable | Unit |
|---|---|
| Temperature | °C |
| Relative humidity | % |
| Precipitation | mm/hour |
| Rain | mm/hour |
| Snowfall | cm |
| Mean sea-level pressure | hPa |
| Cloud cover | % |
| Wind speed | km/h |
| Wind direction | degrees |
| Wind gusts | km/h |

Open-Meteo data is subject to CC BY 4.0 attribution requirements.
Copernicus/ECMWF data attribution should also be retained.

---

# 3. STADIUM DATA PROCESSING AND VALIDATION

## 3.1 Stadium Registry

A verified stadium registry was constructed by reconciling
stadium identifiers, names and geographic coordinates.

The registry preserves source identifiers and the relationship
between source stadium records and canonical match records.

## 3.2 Coordinate Validation

The stadium coordinate audit identified an incorrect coordinate
for Estadio de la Cerámica.

The incorrect coordinate was replaced with:

| Attribute | Corrected value |
|---|---:|
| Stadium | Estadio de la Cerámica |
| City | Villarreal |
| Latitude | 39.94418 |
| Longitude | -0.10343 |

The corrected coordinates were used to repeat the affected
weather API requests.

Four affected match requests were refreshed.

The final coordinate validation identified:

- 428 weather-linked match records
- No missing coordinates
- No invalid latitude/longitude values
- Corrected Villarreal coordinates in all four affected records

Baku Olympic Stadium coordinates were retained because they
were geographically plausible. A broad European longitude
boundary alone was not considered sufficient evidence of an
invalid coordinate.

---

# 4. WEATHER DATA ACQUISITION

## 4.1 Acquisition Manifest

The acquisition manifest contained:

| Attribute | Value |
|---|---:|
| Valid match records | 428 |
| Unique stadiums | 49 |
| Unique stadium-date requests | 428 |
| Duplicate request keys | 0 |

Each request was associated with a stadium location and
a match date.

## 4.2 API Acquisition Results

The initial weather acquisition completed successfully.

| Attribute | Result |
|---|---:|
| Successful requests | 428 |
| Failed requests | 0 |
| Hourly observations | 10,272 |
| Weather variables | 10 |

The hourly dataset was rebuilt after correcting the
Villarreal coordinates.

The corrected version contains 10,272 hourly observations
across 428 unique weather requests.

## 4.3 Weather-to-Match Alignment

The nearest hourly weather observation was aligned with
each match's UTC kickoff timestamp.

Final Step 19C v2 audit:

| Audit | Result |
|---|---:|
| Matches | 428 |
| Missing kickoff timestamps | 0 |
| Missing weather timestamps | 0 |
| Duplicate canonical IDs | 0 |
| Maximum absolute time difference | 15 minutes |
| Median absolute time difference | 15 minutes |
| Within 30 minutes | 428 |
| Beyond 30 minutes | 0 |

The final Step 20B audit reported the following observation
offset distribution:

| Offset from kickoff | Matches |
|---|---:|
| 0 minutes | 129 |
| 5 minutes | 14 |
| 15 minutes | 285 |

These observations are close to kickoff, but not consistently
pre-kickoff.

---

# 5. CANONICAL WEATHER INTEGRATION

The corrected match-level weather dataset was integrated
with the authoritative canonical match dataset.

Final integration results:

| Attribute | Result |
|---|---:|
| Canonical matches | 2,122 |
| Integrated rows | 2,122 |
| Weather-enriched matches | 428 |
| Matches without weather | 1,694 |
| Weather coverage | 20.17% |
| Duplicate canonical IDs | 0 |

The 1,694 matches without weather information are expected
because the supplementary stadium dataset has limited coverage.

The final integrated dataset is:

`ucl_canonical_matches_with_weather_v2.csv`

This file is the authoritative weather-integrated canonical
dataset for this analysis phase.

---

# 6. WEATHER DESCRIPTIVE STATISTICS

The descriptive analysis used 428 weather-enriched matches.

| Variable | Mean | Standard deviation | Minimum | Maximum |
|---|---:|---:|---:|---:|
| Temperature (°C) | 11.150 | 6.064 | -4.3 | 30.7 |
| Humidity (%) | 79.900 | 13.379 | 26 | 99 |
| Precipitation (mm/h) | 0.079 | 0.294 | 0 | 3.3 |
| Pressure (hPa) | 1015.995 | 9.852 | 977.1 | 1040.6 |
| Cloud cover (%) | 58.727 | 38.832 | 0 | 100 |
| Wind speed (km/h) | 11.561 | 7.229 | 0.8 | 42.9 |
| Wind direction (°) | 188.343 | 99.230 | 1 | 360 |
| Wind gusts (km/h) | 23.168 | 13.709 | 4 | 79.6 |

## 6.1 Temperature Distribution

| Temperature category | Matches | Percentage |
|---|---:|---:|
| Below 5°C | 66 | 15.42% |
| 5–10°C | 122 | 28.50% |
| 10–15°C | 131 | 30.61% |
| 15–20°C | 76 | 17.76% |
| Above 20°C | 33 | 7.71% |

![Match-time temperature distribution](../assets/figures/notebook/15_weather_temperature_distribution.png)\n\n*Figure 1. Distribution of temperature observations in the weather-enriched sample.*\n\nThe 10–15°C category contains the largest number of matches.

## 6.2 Humidity Distribution

| Humidity category | Matches | Percentage |
|---|---:|---:|
| 0–40% | 7 | 1.64% |
| 40–60% | 28 | 6.54% |
| 60–80% | 141 | 32.94% |
| 80–100% | 252 | 58.88% |

Most matches in the sample were associated with relatively
high humidity.

## 6.3 Precipitation Distribution

| Condition | Matches | Percentage |
|---|---:|---:|
| No precipitation | 364 | 85.05% |
| Precipitation | 64 | 14.95% |

## 6.4 Wind Distribution

| Wind speed | Matches | Percentage |
|---|---:|---:|
| Below 10 km/h | 221 | 51.64% |
| 10–20 km/h | 150 | 35.05% |
| 20–30 km/h | 45 | 10.51% |
| Above 30 km/h | 12 | 2.80% |

---

# 7. WEATHER QUALITY AND EXTREME-VALUE AUDIT

Step 20B evaluated missing values, unique values, constant
variables, extreme observations, IQR flags, timestamp offsets
and geographic coordinates.

## 7.1 Variable Quality

All eight analytical weather variables contained zero
missing values.

| Variable | Missing | Unique values |
|---|---:|---:|
| Temperature | 0 | 199 |
| Relative humidity | 0 | 59 |
| Precipitation | 0 | 16 |
| Rain | 0 | 16 |
| Snowfall | 0 | 1 |
| Pressure | 0 | 255 |
| Cloud cover | 0 | 87 |
| Wind speed | 0 | 195 |
| Wind direction | 0 | 242 |
| Wind gusts | 0 | 133 |

## 7.2 Redundant and Constant Variables

Precipitation and rain were identical across all 428 records.

Snowfall was constant at zero.

Analytical decisions:

- Retain precipitation.
- Exclude rain as a redundant analytical variable.
- Preserve snowfall in the raw dataset.
- Exclude snowfall from the main analytical feature set.

## 7.3 Extreme Values

IQR-based statistical flags were generated for inspection.

No observations were automatically removed.

An IQR flag does not establish that a measurement is erroneous.
Weather extremes may represent legitimate environmental
conditions.

The maximum observed wind gust and other unusual values were
therefore retained rather than automatically discarded.

## 7.4 Coordinate Quality

Final coordinate audit:

- Invalid coordinate records: 0
- Missing coordinates: 0
- Villarreal coordinate correction: verified

The geographic validation passed.

---

# 8. WEATHER AND MATCH OUTCOME ANALYSIS

The match outcome distribution within the 428-match
weather subset was:

| Outcome | Matches | Percentage |
|---|---:|---:|
| Home Win | 206 | 48.13% |
| Away Win | 125 | 29.21% |
| Draw | 97 | 22.66% |

## 8.1 Precipitation and Goals

| Condition | Matches | Mean home goals | Mean away goals | Mean total goals |
|---|---:|---:|---:|---:|
| No precipitation | 364 | 1.657 | 1.214 | 2.871 |
| Precipitation | 64 | 1.750 | 1.500 | 3.250 |

The observed mean total goals were higher in matches with
recorded precipitation.

This is a descriptive association only. It does not establish
that precipitation caused higher scoring.

## 8.2 Outcome Distribution by Precipitation

| Condition | Away Win | Draw | Home Win |
|---|---:|---:|---:|
| No precipitation | 29.12% | 22.53% | 48.35% |
| Precipitation | 29.69% | 23.44% | 46.88% |

The outcome percentages are relatively similar in these
two groups.

## 8.3 Temperature and Outcomes

Home wins represented:

- 48.48% of matches below 5°C
- 47.54% of matches at 5–10°C
- 41.98% of matches at 10–15°C
- 57.89% of matches at 15–20°C
- 51.52% of matches above 20°C

These are sample-specific descriptive proportions, not
evidence of a temperature effect.

---

# 9. WEATHER CORRELATION ANALYSIS

Spearman correlation coefficients between weather variables
and total regulation-time goals:

| Weather variable | Spearman correlation |
|---|---:|
| Temperature | 0.032 |
| Relative humidity | 0.089 |
| Precipitation | 0.085 |
| Pressure | -0.032 |
| Cloud cover | 0.056 |
| Wind speed | -0.022 |
| Wind direction | 0.037 |
| Wind gusts | -0.006 |

![Weather variable correlation matrix](../assets/figures/notebook/23_weather_correlation_matrix.png)\n\n*Figure 3. Pearson correlation matrix among the eight weather variables.*\n\nAll coefficients are weak in magnitude.

No strong monotonic association between an individual weather
variable and total goals was identified in this sample.

## 9.1 Correlation Between Weather Variables

Two notable relationships:

| Variable pair | Pearson correlation |
|---|---:|
| Wind speed and wind gusts | 0.950 |
| Temperature and relative humidity | -0.387 |

Wind speed and wind gusts contain substantially overlapping
information.

These relationships should be considered if weather variables
are used in future statistical models.

---

# 10. METHODOLOGICAL LIMITATIONS

The following limitations are essential when interpreting
the results.

## 10.1 Incomplete Match Coverage

Only 428 of 2,122 canonical matches have verified
stadium-weather information.

Coverage is 20.17%.

The available supplementary venue dataset does not provide
weather-linked match coverage for 2022/23–2025/26.

Consequently, the weather subset is not a complete or
necessarily representative sample of all UCL matches.

## 10.2 Reanalysis Rather Than Stadium Sensors

ERA5 provides gridded reanalysis estimates.

It does not measure exact pitch-level or stadium-level
conditions through local instruments.

Local stadium microclimates may differ from the gridded
weather estimates.

## 10.3 Kickoff-Time Alignment

Weather observations were selected from the nearest available
hourly observation.

The final offsets include observations at kickoff and after
kickoff.

Therefore, the observations cannot consistently represent
information available before a match began.

## 10.4 Descriptive Rather Than Causal Analysis

The analysis describes associations between weather,
match outcomes and goals.

It does not establish causal relationships.

Potential confounding factors include:

- Team strength
- Home advantage
- Competition format
- Stadium characteristics
- Season and calendar effects
- Match importance
- Tactical differences

No statistical significance tests or causal identification
methods were part of this descriptive phase.

## 10.5 Small Subgroups

Some weather categories contain relatively few matches.

For example, only 12 matches had wind speeds above 30 km/h.

Percentages calculated from small subgroups should be
interpreted cautiously.

---

# 11. IMPLICATIONS FOR MACHINE LEARNING

The current weather dataset will not be added to the existing
pre-match prediction model.

Reasons:

1. Some observations occur after kickoff.
2. Weather coverage is limited to 428 matches.
3. Coverage is absent for the latest four completed seasons
   in the supplementary venue dataset.
4. ERA5 reanalysis observations are not equivalent to
   forecasts available before kickoff.

Using post-kickoff observations as pre-match predictors could
introduce temporal information leakage.

A future predictive weather module would require archived
weather forecasts or forecast products timestamped before
the prediction cutoff.

The weather dataset remains useful for:

- Descriptive research
- Stadium-weather profiling
- Historical environmental analysis
- Exploratory statistical research
- Future forecast-data integration

---

# 12. FINAL DATASET AND OUTPUT INVENTORY

Important outputs from the stadium and weather analysis:

## Stadium

- `european_stadiums_2026-09-14.geojson`
- `verified_stadium_registry_v2.csv`
- `statsbomb_final_venue_coordinates_v1.csv`

## Weather Acquisition

- `ucl_weather_acquisition_manifest_v1.csv`
- `ucl_weather_hourly_428_v2.csv`
- `ucl_weather_failed_requests_v1.csv`
- `ucl_match_level_weather_428_v2.csv`
- `ucl_weather_kickoff_alignment_audit_v2.csv`

## Canonical Integration

- `ucl_canonical_matches_with_weather_v2.csv`
- `ucl_weather_descriptive_statistics_428_v2.csv`

## Weather EDA and Quality

- `ucl_weather_eda_dataset_428_v1.csv`
- `weather_quality_variable_audit_v1.csv`
- `weather_quality_extreme_records_v1.csv`
- `weather_quality_iqr_flags_v1.csv`
- `weather_quality_time_offset_audit_v1.csv`

## Step 20C Outputs

- `weather_descriptive_statistics.csv`
- `season_wise_weather_summary.csv`
- `weather_correlation_matrix.csv`
- `weather_spearman_matrix.csv`
- `weather_by_match_outcome.csv`
- `weather_goal_spearman_correlation.csv`
- `weather_eda_step20c_dataset.csv`
- Weather distribution and seasonal charts

---

# 13. FINAL CONCLUSION

The Stadium and Weather Analysis module successfully
integrated verified stadium coordinates and historical
weather information for 428 UEFA Champions League matches.

The data passed the final structural, missing-value,
timestamp-alignment and coordinate validation checks.

The descriptive analysis identified several patterns in
historical weather conditions and match statistics.
However, the observed correlations with total goals were
weak, and the available data does not support causal claims.

The incomplete coverage and post-kickoff observation
timestamps make the current dataset unsuitable for direct
pre-match prediction.

The module is therefore finalized as a separate descriptive
research component of UCL Match Intelligence 2026.

**Final Status: COMPLETED**

---

# 14. ATTRIBUTION AND LICENSING

Data and attribution references:

1. Open-Meteo Historical Weather API:
   https://open-meteo.com/en/docs/historical-weather-api

2. European Football Stadiums dataset:
   https://drawonamap.com/datasets/european-football-stadiums/

3. CharlieGnomo Champions UEFA Data:
   https://github.com/CharlieGnomo/champions_uefa_data

4. UEFA Champions League canonical match sources:
   OpenFootball and FootballCSV.

Relevant source licences and attribution requirements
must be preserved when publishing or redistributing
derived datasets.

---

**End of Report**
