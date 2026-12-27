# SunCast
Forecasts a solar plant's AC power one hour ahead.

## Data
"Solar Power Generation Data" (Kaggle), Plant 1: generation and weather files.
Put both CSV files in `data/`.

## Method
Cleaned and combined the data, split it by time (80:20),
and compared Linear Regression with Random Forest.

## Results (test data)
| Model | MAE | RMSE | R2 |
|---|---|---|---|
| Baseline | 2285 | 3845 | 0.767 |
| Linear Regression | 2579 | 3718 | 0.782 |
| Random Forest | 1855 | 3456 | 0.812 |

Daytime MAE: Random Forest 3224, baseline 4011.

![Actual vs predicted](images/actual_vs_predicted.png)

## How to run
1. `pip install -r requirements.txt`
2. Run the notebook.
3. `python backend/app.py`
4. Open `frontend/index.html` with Live Server.

## Limitations and improvements
Only about a month of data from one plant. No time-of-day or cloud
forecast features. Adding these could improve the forecasts.