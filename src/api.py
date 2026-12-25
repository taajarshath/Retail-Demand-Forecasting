from pathlib import Path

import pandas as pd
from fastapi import FastAPI, Query

ROOT = Path(__file__).resolve().parents[1]

app = FastAPI(
    title="Retail Demand Forecasting API",
    description="Retail demand forecasts and inventory planning",
    version="1.0.0"
)

forecast = pd.read_csv(
    ROOT / "reports/future_forecast.csv"
)

inventory = pd.read_csv(
    ROOT / "reports/inventory_recommendations.csv"
)

monthly = pd.read_csv(
    ROOT / "reports/monthly_demand_forecast.csv"
)


@app.get("/")
def home():
    return {
        "project": "Retail Demand Forecasting",
        "model": "XGBoost",
        "status": "API running",
        "documentation": "/docs"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "forecast_records": len(forecast),
        "inventory_records": len(inventory)
    }


@app.get("/summary")
def summary():
    return {
        "total_forecast_demand": round(
            float(forecast["predicted_sales"].sum())
        ),
        "total_predictions": len(forecast),
        "stores": int(forecast["store"].nunique()),
        "products": int(forecast["item"].nunique()),
        "forecast_days": int(forecast["date"].nunique()),
        "monthly_demand": monthly.to_dict(orient="records")
    }


@app.get("/forecast")
def get_forecast(
    store: int = Query(..., ge=1, le=10),
    item: int = Query(..., ge=1, le=50)
):
    result = forecast[
        (forecast["store"] == store) &
        (forecast["item"] == item)
    ].sort_values("date")

    return {
        "store": store,
        "item": item,
        "total_demand": round(
            float(result["predicted_sales"].sum()), 2
        ),
        "records": len(result),
        "forecast": result.to_dict(orient="records")
    }


@app.get("/inventory")
def get_inventory(
    store: int = Query(..., ge=1, le=10),
    item: int = Query(..., ge=1, le=50)
):
    result = inventory[
        (inventory["store"] == store) &
        (inventory["item"] == item)
    ]

    return result.iloc[0].to_dict()