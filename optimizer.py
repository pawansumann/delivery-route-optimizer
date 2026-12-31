import math
from typing import List, Dict, Tuple


def calculate_distance(coord1: Tuple[float, float], coord2: Tuple[float, float]) -> float:
    """
    Calculates the straight-line distance in kilometers (km) between two
    GPS coordinates (lat, lon) using the Haversine formula.
    """
    lat1, lon1 = coord1
    lat2, lon2 = coord2

    R = 6371.0  # Earth's radius in kilometers

    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)

    a = (math.sin(dlat / 2) ** 2 +
         math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) *
         math.sin(dlon / 2) ** 2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return round(R * c, 2)


def calculate_total_distance(locations: List[Dict]) -> float:
    """Calculates the total route distance for a given sequence of stops."""
    total = 0.0
    for i in range(len(locations) - 1):
        total += calculate_distance(
            (locations[i]["lat"], locations[i]["lon"]),
            (locations[i + 1]["lat"], locations[i + 1]["lon"])
        )
    return round(total, 2)


def optimize_route(locations: List[Dict]) -> Dict:
    """
    Computes a shorter delivery route using the Nearest Neighbor heuristic.
    Falls back to the original input order if the heuristic produces a longer route.
    Time Complexity: O(N^2), where N is the number of stops.
    """
    if len(locations) < 2:
        return {
            "optimized_order": locations,
            "original_distance_km": 0.0,
            "total_distance_km": 0.0,
            "saved_km": 0.0,
            "saved_percent": 0.0
        }

    original_distance = calculate_total_distance(locations)

    unvisited = locations.copy()
    current = unvisited.pop(0)  # First location = Warehouse / Starting Point
    route = [current]
    total_distance = 0.0

    while unvisited:
        nearest_stop = None
        min_distance = float("inf")

        for stop in unvisited:
            dist = calculate_distance(
                (current["lat"], current["lon"]),
                (stop["lat"], stop["lon"])
            )
            if dist < min_distance:
                min_distance = dist
                nearest_stop = stop

        total_distance += min_distance
        route.append(nearest_stop)
        unvisited.remove(nearest_stop)
        current = nearest_stop

    total_distance = round(total_distance, 2)

    # Fallback: return the original order if Nearest Neighbor yields a longer route
    if total_distance > original_distance:
        route = locations
        total_distance = original_distance

    saved_km = round(original_distance - total_distance, 2)
    saved_percent = round((saved_km / original_distance) * 100, 1) if original_distance > 0 else 0.0

    return {
        "optimized_order": route,
        "original_distance_km": original_distance,
        "total_distance_km": total_distance,
        "saved_km": saved_km,
        "saved_percent": saved_percent
    }