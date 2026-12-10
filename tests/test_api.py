from fastapi.testclient import TestClient

from freight.api import app

client = TestClient(app)


def test_quote_without_coupon() -> None:
    response = client.post("/quote", json={"weight_kg": "10", "region": "southeast"})
    assert response.status_code == 200
    body = response.json()
    assert body["currency"] == "BRL"
    assert body["total"] == "35.00"


def test_quote_with_valid_coupon() -> None:
    response = client.post(
        "/quote", json={"weight_kg": "10", "region": "southeast", "coupon_code": "PROMO10"}
    )
    assert response.status_code == 200
    assert response.json()["total"] == "31.50"


def test_unknown_coupon_returns_404() -> None:
    response = client.post(
        "/quote", json={"weight_kg": "10", "region": "south", "coupon_code": "NOPE"}
    )
    assert response.status_code == 404


def test_invalid_region_returns_422() -> None:
    response = client.post("/quote", json={"weight_kg": "10", "region": "moon"})
    assert response.status_code == 422


def test_non_positive_weight_returns_422() -> None:
    response = client.post("/quote", json={"weight_kg": "0", "region": "south"})
    assert response.status_code == 422
