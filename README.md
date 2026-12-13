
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

```bash
pip install pandas numpy scikit-learn plotly streamlit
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
