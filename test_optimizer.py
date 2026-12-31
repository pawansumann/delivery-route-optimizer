from fastapi.testclient import TestClient

from main import app
from optimizer import optimize_route

client = TestClient(app)


def test_optimize_route_preserves_stops_and_start():
    stops = [
        {"name": "Warehouse", "lat": 26.8549, "lon": 75.8243},
        {"name": "Vaishali Nagar", "lat": 26.9124, "lon": 75.7438},
        {"name": "C-Scheme", "lat": 26.9061, "lon": 75.8037},
        {"name": "Mansarovar", "lat": 26.8682, "lon": 75.7634},
    ]
    result = optimize_route(stops)

    assert len(result["optimized_order"]) == len(stops)
    assert result["optimized_order"][0]["name"] == "Warehouse"
    assert result["total_distance_km"] <= result["original_distance_km"]


def test_optimize_route_two_stops():
    stops = [
        {"name": "Warehouse", "lat": 26.8549, "lon": 75.8243},
        {"name": "C-Scheme", "lat": 26.9061, "lon": 75.8037},
    ]
    result = optimize_route(stops)

    assert len(result["optimized_order"]) == 2
    assert result["optimized_order"][0]["name"] == "Warehouse"
    assert result["total_distance_km"] == result["original_distance_km"]


def test_optimize_route_single_stop():
    stops = [{"name": "Warehouse", "lat": 26.8549, "lon": 75.8243}]
    result = optimize_route(stops)

    assert len(result["optimized_order"]) == 1
    assert result["total_distance_km"] == 0.0
    assert result["saved_km"] == 0.0


def test_api_optimize_valid_request():
    payload = {
        "locations": [
            {"name": "Warehouse", "lat": 26.8549, "lon": 75.8243},
            {"name": "C-Scheme", "lat": 26.9061, "lon": 75.8037},
        ]
    }
    response = client.post("/api/optimize", json=payload)

    assert response.status_code == 200
    data = response.json()
    assert "route_id" in data
    assert data["total_distance_km"] <= data["original_distance_km"]


def test_api_optimize_rejects_single_stop():
    payload = {
        "locations": [
            {"name": "Warehouse", "lat": 26.8549, "lon": 75.8243},
        ]
    }
    response = client.post("/api/optimize", json=payload)

    assert response.status_code == 400
    assert "at least 2 locations" in response.json()["detail"]


def test_api_optimize_rejects_out_of_area_stop():
    payload = {
        "locations": [
            {"name": "Warehouse", "lat": 26.8549, "lon": 75.8243},
            {"name": "Delhi", "lat": 28.6139, "lon": 77.2090},
        ]
    }
    response = client.post("/api/optimize", json=payload)

    assert response.status_code == 400
    assert "not available" in response.json()["detail"]


def test_api_optimize_rejects_too_many_stops():
    payload = {
        "locations": [
            {"name": f"Stop {i}", "lat": 26.85 + (i * 0.001), "lon": 75.80}
            for i in range(21)
        ]
    }
    response = client.post("/api/optimize", json=payload)

    assert response.status_code == 422