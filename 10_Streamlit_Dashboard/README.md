# UCL Match Intelligence 2026 — Streamlit Dashboard

Streamlit dashboard for UEFA Champions League historical analytics, using the curated canonical dataset and existing serialized model artifacts.

## Run locally
From the repository root:

```bash
pip install -r 10_Streamlit_Dashboard/requirements.txt
streamlit run 10_Streamlit_Dashboard/app.py
```

## Modules
- **Overview:** historical dataset summary and recent results.
- **Match Predictor:** builds the saved model's 48 pre-match features from completed UCL history and loads existing serialized models. It does not retrain or overwrite them.
- **Team Intelligence:** historical W/D/L, points, goals for/against, season breakdown, recent form and head-to-head.
- **Data Explorer:** filters canonical match records and exports the filtered rows as CSV.
- **Player Analytics:** displays event-derived player leaderboards and match-level metrics from 334 lineup player records and 34,825 events across nine UCL finals (2010–2019). Shootout shots/goals are excluded. This is not full-season coverage; no 360 data was found.
- **Weather & Stadium:** reports the separately audited weather subset (428 matches, 49 stadiums, 2010/11–2021/22). This is descriptive ERA5 reanalysis, not direct stadium-sensor data, and is not used in prediction.
- **Live Match Center:** disabled until a verified live-data provider and its coverage/licensing are established.

## Model inventory
- Logistic Regression: match-result probabilities.
- Poisson Regression: expected home goals.
- Poisson Regression: expected away goals.
- Dummy Mean: total-goals baseline; not a learned match-specific model.

The models are loaded from `models/`; the dashboard does not retrain them.

## Weather data note
The research report documents 428 weather-enriched matches (20.17% of 2,122 canonical matches), 49 stadiums and 12 seasons through 2021/22. The report's quality audit found no missing weather values or invalid coordinates in that subset. The nearest hourly observation was within 30 minutes of kickoff, but not consistently before kickoff. The weather-enriched dataset is a separate research artifact; the dashboard currently presents its documented coverage and limitations, not a full match-level weather explorer.

## Important limitations
- The predictor uses UCL history only; domestic-league form, injuries, lineups, transfers and live market information are not included.
- Season-opening match date is an input because `season_elapsed_days` is measured from the first UCL match of that season.
- Historical model evaluation does not by itself establish live forecasting performance.
- Draw prediction is weak, and total-goals prediction uses a Dummy Mean baseline.
- Player-event coverage is limited to nine finals; no missing player statistics are fabricated. See the ingestion audit in 09_Documentation.
- Live fixtures/scores are not connected to a verified provider.
- Predictions are estimates, not guaranteed scores.

## Deployment
Configured Streamlit Community Cloud app:
https://ucl-match-intelligence-2026-hsz3vpyadkg8x67zdzr26f.streamlit.app/

A GitHub push may trigger a cloud rebuild, but successful deployment must be confirmed on the hosted app.
