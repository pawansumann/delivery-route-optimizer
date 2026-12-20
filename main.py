from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List

from optimizer import optimize_route
from database import init_db, save_route, get_recent_routes

app = FastAPI(title="Delivery Route Optimizer API")

# App start hote hi database aur table create kar do
init_db()


class Location(BaseModel):
    name: str
    lat: float
    lon: float


class RouteRequest(BaseModel):
    locations: List[Location]


@app.get("/")
def serve_home():
    """Interactive map frontend (index.html) serve karta hai."""
    return FileResponse("index.html")


@app.post("/api/optimize")
def optimize(request: RouteRequest):
    """Locations list lega, shortest route nikalega aur SQLite mein save karega."""
    if len(request.locations) < 2:
        raise HTTPException(status_code=400, detail="Kam se kam 2 locations bhejo.")

    stops = [loc.model_dump() for loc in request.locations]
    result = optimize_route(stops)
    route_id = save_route(result["optimized_order"], result["total_distance_km"])

    return {
        "route_id": route_id,
        "optimized_order": result["optimized_order"],
        "original_distance_km": result["original_distance_km"],
        "total_distance_km": result["total_distance_km"],
        "saved_km": result["saved_km"],
        "saved_percent": result["saved_percent"],
    }


@app.get("/api/routes")
def list_routes():
    """Database mein saved latest routes return karta hai."""
    return {"routes": get_recent_routes()}