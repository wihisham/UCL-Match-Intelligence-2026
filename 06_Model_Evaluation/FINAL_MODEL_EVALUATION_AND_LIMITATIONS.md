# UCL Match Intelligence 2026
## Final Model Evaluation and Limitations

### 1. Evaluation design

- Historical dataset: 2,122 UCL matches.
- Seasons: 2010/11 to 2025/26.
- Chronological train/validation/test split.
- Training: 1,464 matches.
- Validation: 275 matches.
- Test: 383 matches.
- Same-date matches were kept within the same split.
- Test data was not used for model selection.

### 2. Selected models

| Task | Selected model |
|---|---|
| Match result | Logistic Regression, C=10 |
| Home goals | Scaled Poisson Regression |
| Away goals | Scaled Poisson Regression |
| Total goals | Dummy Mean baseline |

### 3. Final test results

#### Match result
- Accuracy: 0.5457
- Macro F1: 0.4138
- Log loss: 0.9839
- Away Win F1: 0.51
- Draw F1: 0.07
- Home Win F1: 0.66

#### Goal prediction
- Home Goals MAE: 1.2105
- Home Goals RMSE: 1.5502
- Home Goals R2: 0.0478
- Away Goals MAE: 1.0334
- Away Goals RMSE: 1.3253
- Away Goals R2: 0.0960
- Total Goals MAE: 1.5417
- Total Goals RMSE: 2.0004
- Total Goals R2: -0.0396

### 4. Season-wise test findings

| Season | Matches | Accuracy | Macro F1 |
|---|---:|---:|---:|
| 2023/24 | 5 | 0.8000 | 0.6000 |
| 2024/25 | 189 | 0.5132 | 0.3804 |
| 2025/26 | 189 | 0.5714 | 0.4413 |

The 2023/24 test sample contains only five matches and is not statistically representative.

### 5. Key limitations

1. Draw prediction is weak. Only 3 of 61 test draws were correctly classified.
2. Match result macro F1 declined from 0.4779 on validation to 0.4138 on test.
3. Home and away goal prediction showed limited explanatory power, with low positive R2.
4. Total-goals prediction did not outperform the mean baseline on the test set.
5. The test set is dominated by the 2024/25 and 2025/26 league-phase format.
6. Historical training data contains no completed season using the new league-phase format before 2024/25.
7. Stage and round metadata are incomplete.
8. Half-time scores are incomplete.
9. Player-level statistics are not available consistently across the full historical period.
10. Historical weather and stadium features have not yet been integrated.
11. The project uses regulation-time goals for its principal match targets. Extra-time and penalty-shootout outcomes are separate.
12. Predictions are not calibrated or suitable for high-stakes decisions.

### 6. Research conclusion

The experiments identify measurable predictive signal in historical team-form features, particularly for home and away goal estimation. However, match-result classification remains limited by poor draw recognition, and total-goals prediction does not outperform a simple mean baseline on the chronological test set.

The results should be interpreted as an initial reproducible benchmark, not as a highly accurate forecasting system.

### 7. Reproducibility

The final evaluation uses the frozen validation-selected configurations and the untouched chronological test set. Prediction-level and metric-level outputs are stored separately.