from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from typing import List

from optimizer import optimize_route
from database import init_db, save_route, get_recent_routes

app = FastAPI(title="Delivery Route Optimizer API")

# Initialize database and tables on app startup
init_db()


class Location(BaseModel):
    name: str = Field(..., min_length=1, max_length=120)
    lat: float
    lon: float


class RouteRequest(BaseModel):
    locations: List[Location] = Field(..., max_length=20)


def is_serviceable(lat: float, lon: float) -> bool:
    """Check if the coordinates fall within the configured service area."""
    return (26.70 <= lat <= 27.05) and (75.60 <= lon <= 76.00)


@app.get("/")
def serve_home():
    """Serve the interactive map frontend (index.html)."""
    return FileResponse("index.html")


@app.post("/api/optimize")
def optimize(request: RouteRequest):
    """Validate stops, compute the optimized route, and save it to SQLite."""
    if len(request.locations) < 2:
        raise HTTPException(
            status_code=400,
            detail="Please provide at least 2 locations to optimize."
        )

    for loc in request.locations:
        if not is_serviceable(loc.lat, loc.lon):
            raise HTTPException(
                status_code=400,
                detail=f"We are not available at '{loc.name}' yet. Please select a serviceable location."
            )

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
    """Return the most recently saved routes from the database."""
    return {"routes": get_recent_routes()}