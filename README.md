# Sales Demand Forecasting

A machine learning application that analyzes historical sales data and predicts future product demand using time-series forecasting techniques.

## Features

- Historical sales data analysis
- Data cleaning and preprocessing
- Time-series feature engineering
- Lag features and rolling averages
- Random Forest regression
- Seasonal baseline comparison
- Future sales predictions
- Interactive forecasting dashboard
- Downloadable forecast results

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Plotly
- Streamlit

## Dataset

[Store Item Demand Forecasting - Kaggle](https://www.kaggle.com/competitions/demand-forecasting-kernels-only/data)

The dataset contains historical sales information for different stores and products.

## Project Workflow

1. Import historical sales data.
2. Clean and organize records chronologically.
3. Analyze historical sales patterns.
4. Create time-series features.
5. Split training and testing data chronologically.
6. Train a Random Forest regression model.
7. Evaluate forecasting performance.
8. Generate and visualize future predictions.

## Evaluation Metrics

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- Seasonal baseline comparison

## Installation

Use Python 3.11 or 3.12. Clone the repository and create a virtual environment (macOS/Linux):

```bash
git clone https://github.com/rejan-isufi/sales-demand-forecasting.git
cd sales-demand-forecasting
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

## Business Applications

- Inventory management
- Demand planning
- Retail analytics
- Business forecasting
- Supply chain optimization

## Input and evaluation

Run with synthetic daily sales or upload a CSV containing `date` and `sales`, optionally with `store` and `item`. Select one series and provide at least 100 consecutive daily records; missing days must be resolved before training. The final 30 days are held out chronologically. Recursive predictions use prior predictions rather than future actual sales, and results are compared with a weekly seasonal baseline. No real-data accuracy or business outcome is claimed.

## Repository structure

| File | Purpose |
| --- | --- |
| `app.py` | Main application |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Excludes local environments, data and secrets |
| `tests/test_smoke.py` | Basic automated smoke tests |
| `.github/workflows/tests.yml` | GitHub Actions test workflow |

## Testing

```bash
python -m unittest discover -s tests -v
```

The [Actions tab](https://github.com/rejan-isufi/sales-demand-forecasting/actions) shows automated test runs. Smoke tests check basic behavior, not production readiness.

## Future Improvements

- Additional forecasting models
- Hyperparameter optimization
- Prediction intervals
- Rolling-origin validation
- Automated model retraining

## Project Status

AI-assisted learning project. Real-data evaluation and end-to-end testing are pending. Forecasts are educational estimates rather than validated business recommendations.

## Author

Rejan Isufi | Data Science & Artificial Intelligence Student

[GitHub Profile](https://github.com/rejan-isufi)
