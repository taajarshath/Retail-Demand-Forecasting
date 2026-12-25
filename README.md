# Retail Demand Forecasting

An end-to-end machine learning project for forecasting retail demand
and supporting inventory replenishment decisions.

## Project Highlights

- 913,000 historical sales records
- 10 stores and 50 products
- 500 store-product time series
- 25 engineered features
- 90-day demand forecast
- 45,000 future predictions
- Inventory planning recommendations
- FastAPI backend and Streamlit dashboard

## Technology Stack

- Python 3.11
- NumPy and Pandas
- Matplotlib and Seaborn
- Scikit-learn
- XGBoost and LightGBM
- Jupyter Notebook
- FastAPI
- Streamlit
- Git and GitHub

## Model Performance

| Metric | Result |
|---|---:|
| Validation sMAPE | 11.0384% |
| Final holdout sMAPE | 12.4147% |
| Holdout MAE | 5.8978 |
| Holdout RMSE | 7.6613 |
| Holdout R2 | 0.9277 |
| Holdout baseline sMAPE | 17.8552% |
| Relative baseline error reduction | 30.47% |

The selected algorithm is a tuned XGBoost regressor.

## Forecast Results

The forecast covers January 1 to March 31, 2018.

- Estimated total demand: 2,148,055 units
- Highest forecast demand month: March 2018
- Highest forecast demand store: Store 2
- Highest forecast demand product: Item 15

## Project Workflow

1. Dataset collection and exploration
2. Data cleaning and validation
3. Calendar, lag and rolling feature engineering
4. Seasonal naive baseline
5. Machine learning model comparison
6. Hyperparameter tuning and chronological holdout evaluation
7. Future demand forecasting
8. Inventory planning
9. FastAPI and Streamlit integration
10. API testing

## Repository Structure

```text
Retail_Demand_Forecasting/
├── notebooks/
│   ├── 01_data_analysis.ipynb
│   ├── 02_feature_engineering_baseline.ipynb
│   ├── 03_model_training.ipynb
│   ├── 04_model_optimization_evaluation.ipynb
│   ├── 05_future_forecasting.ipynb
│   └── 06_inventory_planning.ipynb
├── src/
│   ├── api.py
│   └── dashboard.py
├── tests/
│   └── test_api.py
├── .gitignore
├── requirements-lock.txt
└── README.md
```

## Dataset

Kaggle Store Item Demand Forecasting Challenge:

https://www.kaggle.com/competitions/demand-forecasting-kernels-only/data

The dataset, generated predictions and trained model artifacts
are excluded from this repository.

## Installation

From the repository root on Windows PowerShell:

```powershell
py -3.11 -m venv .venv
& .\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt

New-Item -ItemType Directory -Force -Path data/raw,data/processed,models,reports/figures
```

Download the competition dataset using an authorized Kaggle account
and extract train.csv, test.csv and sample_submission.csv into data/raw.

Open the notebooks in VS Code, select the project's Python environment
and execute all six notebooks in numerical order.

This generates the model artifacts and reports required by the API.

## Run FastAPI

```powershell
& .\.venv\Scripts\python.exe -m uvicorn src.api:app --host 127.0.0.1 --port 8000
```

API documentation: http://127.0.0.1:8000/docs

## Run Streamlit

In a separate PowerShell terminal:

```powershell
& .\.venv\Scripts\python.exe -m streamlit run src/dashboard.py
```

Dashboard: http://localhost:8501

## Run Tests

After generating the reports:

```powershell
& .\.venv\Scripts\python.exe -m pytest tests -v
```

## Project Visualizations

### Machine Learning Model Comparison

![Model Comparison](docs/images/model_comparison.png)

### Actual vs Predicted Sales

![Model Evaluation](docs/images/final_forecast_evaluation.png)

### 90-Day Demand Forecast

![Demand Forecast](docs/images/future_demand_forecast.png)

### Inventory Planning and Business Insights

![Inventory Planning](docs/images/inventory_planning.png)


## Limitations

- Forecasts represent a historical forecasting demonstration.
- Actual competition test sales are unavailable.
- Inventory recommendations use assumed supplier lead time,
  review period and nominal service level.
- Actual inventory information is not available.
- The API serves precomputed forecasts rather than arbitrary-date
  live model inference.

## Reference and Attribution

Reference repository by Yahya Osama:

https://github.com/Yahya-osama-mohmamed/store-demand-forecasting

This portfolio implementation incorporates horizon-safe feature
engineering, chronological holdout evaluation, baseline comparison
and illustrative inventory planning.

## Author

Taaj Arshath

Data Science and GenAI Portfolio Project

