from optimizer import optimize_route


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