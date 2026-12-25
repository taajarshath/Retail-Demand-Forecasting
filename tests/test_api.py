from fastapi.testclient import TestClient
from src.api import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["forecast_records"] == 45000
    assert response.json()["inventory_records"] == 500


def test_summary():
    response = client.get("/summary")
    assert response.status_code == 200
    result = response.json()
    assert result["stores"] == 10
    assert result["products"] == 50
    assert result["forecast_days"] == 90


def test_forecast():
    response = client.get("/forecast?store=1&item=1")
    assert response.status_code == 200
    result = response.json()
    assert result["records"] == 90
    assert len(result["forecast"]) == 90
    assert all(
        row["predicted_sales"] >= 0
        for row in result["forecast"]
    )


def test_inventory():
    response = client.get("/inventory?store=1&item=1")
    assert response.status_code == 200
    result = response.json()
    assert result["safety_stock"] == 20
    assert result["reorder_point"] == 133
    assert result["target_inventory"] == 253


def test_invalid_input():
    assert client.get(
        "/forecast?store=11&item=1"
    ).status_code == 422

    assert client.get(
        "/forecast?store=1&item=51"
    ).status_code == 422
