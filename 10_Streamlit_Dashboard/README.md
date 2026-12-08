# UCL Match Intelligence 2026

Streamlit dashboard for UEFA Champions League analytics, using the project's saved historical datasets and serialized ML models.

## Match Predictor

The Match Predictor accepts an upcoming fixture, kickoff date, and season-opening match date. It builds the saved model's 48 pre-match features from completed UCL history only, then runs the existing serialized models:

- Logistic Regression: match-result probabilities
- Poisson Regression: expected home goals
- Poisson Regression: expected away goals
- Dummy Mean: total-goals baseline

The models are loaded from `models/`; the dashboard does not retrain or overwrite them.

## Other modules

- Historical match overview
- Live Match Center (provider integration pending)
- Team intelligence
- Player analytics (currently limited to nine StatsBomb UCL finals)
- Weather and stadium analysis
- Historical data explorer

## Important limitations

- The predictor uses UCL history only. Domestic-league form, injuries, lineups, transfers, and live market information are not included.
- The season-opening match date is an input because `season_elapsed_days` is measured from the first UCL match of that season.
- The models were evaluated on historical data; the upcoming-fixture interface is not yet independently validated as a live forecasting system.
- The total-goals model is a DummyRegressor baseline, not a learned match-specific model.
- Predictions are estimates, not guaranteed scores.

## Deployment

Hosted independently through Streamlit Community Cloud.
