# Delivery Route Optimizer (TSP + OSRM)

A FastAPI-based backend microservice and interactive map tool that solves the multi-stop delivery routing problem (Traveling Salesperson Problem heuristic) using the Haversine formula, Nearest Neighbor algorithm, and OSRM real-world road routing.

## Features
- **Route Optimization:** Calculates shortest delivery sequence using the Haversine distance formula and Nearest Neighbor heuristic (`O(N²)` time complexity).
- **Real Road Routing:** Integrates with the OSRM API to draw real driving paths and compute actual driving distance (km) and ETA (minutes).
- **Savings Metrics:** Compares unoptimized vs. optimized route distance and displays total distance saved (%).
- **Interactive Map UI:** Built with Leaflet.js — click anywhere on the map to add delivery stops, view numbered pins, and reload previous routes.
- **Persistent History:** Stores optimized routes in SQLite using raw SQL queries (`CREATE TABLE`, `INSERT`, `SELECT`).
- **Auto API Docs:** Interactive Swagger UI available at `/docs`.

## Tech Stack
- **Backend:** Python, FastAPI, Pydantic, Uvicorn
- **Database:** SQLite (raw SQL via Python's built-in `sqlite3`)
- **Frontend:** HTML, CSS, JavaScript, Leaflet.js
- **External API:** OSRM (Open Source Routing Machine)

## Run Locally
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Install dependencies:
pip install -r requirements.txt
# Run server:
uvicorn main:app --reload
```