from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from typing import List, Optional, Literal
from pydantic import BaseModel
from datetime import datetime
import httpx
import logging
import os
import asyncio
import pathlib
from phable import open_haxall_client
from dotenv import load_dotenv

# Load environment variables from .env file FIRST, before importing config
# Zoek .env in de backend directory (waar dit script staat)
backend_dir = pathlib.Path(__file__).parent
env_path = backend_dir / ".env"
load_dotenv(dotenv_path=env_path)

# Import config AFTER loading .env file
from config import get_skyspark_config

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

# Cache voor SkySpark data om API calls te beperken
_skyspark_cache = {
    "data": None,
    "timestamp": None,
    "cache_duration_seconds": 20  # Cache voor 20 seconden (synchroniseert met frontend polling)
}

def clear_skyspark_cache():
    """Clear de SkySpark cache (handig voor development/testing)"""
    global _skyspark_cache
    _skyspark_cache["data"] = None
    _skyspark_cache["timestamp"] = None
    logger.info("SkySpark cache cleared")

# CORS middleware to allow frontend to connect
# Note: When frontend is served by backend (same origin), CORS is not needed
# But we still allow it for development mode with separate frontend server
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite dev server
        "http://localhost:3000",  # Alternative dev server
        "http://localhost:4173",  # Vite preview server
        "http://127.0.0.1:5173",
        "http://127.0.0.1:4173",
        "http://0.0.0.0:8000",  # Allow when accessed via 0.0.0.0 (same origin)
        "http://localhost:8000",  # Allow when accessed via localhost (same origin)
        "http://127.0.0.1:8000",  # Allow when accessed via 127.0.0.1 (same origin)
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChargingPoleData(BaseModel):
    id: int
    poleName: str
    status: str  # "Laden", "Beschikbaar", "Vol"
    power: float | None = None  # kW
    energy_delivered: float | None = None  # kWh
    connected_duration: int | None = None  # minutes
    max_power: int | None = None
    statusCharging: float | None = None  # Percentage (0-100) voor laadprogress balk
    message: str | None = None

class MonitoringResponse(BaseModel):
    timestamp: str
    amountOfPoles: int
    poles: List[ChargingPoleData]
    dataSource: str  # "skyspark", "dummy6", "dummy8", "dummy14"
    error: Optional[str] = None  # Error message if SkySpark API failed

# Check if frontend/dist exists for static file serving
frontend_dist_path = backend_dir.parent / "frontend" / "dist"

@app.get("/")
def read_root():
    if frontend_dist_path.exists():
        index_path = frontend_dist_path / "index.html"
        if index_path.exists():
            return FileResponse(str(index_path))
    return {"message": "Laadpaal Monitoring API"}

@app.post("/api/clear-cache")
def clear_cache():
    """Clear de SkySpark cache (voor development/testing)"""
    clear_skyspark_cache()
    return {"message": "Cache cleared", "status": "success"}

def get_dummy_data_6():
    """Returns dummy data for 6 charging poles (1 row)"""
    return [
        {
            "id": 1,
            "poleName": "Paal 1 - Socket 1",
            "status": "Laden",
            "power": 11.2,
            "energy_delivered": 18.5,
            "connected_duration": 95,
            "max_power": 22
        },
        {
            "id": 2,
            "poleName": "Paal 2 - Socket 1",
            "status": "Laden",
            "power": 7.4,
            "energy_delivered": 12.3,
            "connected_duration": 100,
            "max_power": 11
        },
        {
            "id": 3,
            "poleName": "Paal 3 - Socket 1",
            "status": "Beschikbaar",
            "power": None,
            "energy_delivered": None,
            "connected_duration": None,
            "max_power": None
        },
        {
            "id": 4,
            "poleName": "Paal 4 - Socket 1",
            "status": "Laden",
            "power": 22.0,
            "energy_delivered": 45.2,
            "connected_duration": 123,
            "max_power": 22
        },
        {
            "id": 5,
            "poleName": "Paal 5 - Socket 1",
            "status": "Vol",
            "power": None,
            "energy_delivered": 52.8,
            "connected_duration": 145,
            "max_power": None,
            "message": "Auto aangesloten"
        },
        {
            "id": 6,
            "poleName": "Paal 6 - Socket 1",
            "status": "Beschikbaar",
            "power": None,
            "energy_delivered": None,
            "connected_duration": None,
            "max_power": None
        }
    ]

def get_dummy_data_8():
    """Returns dummy data for 8 charging poles (2 rows: 4+4)"""
    base_poles = get_dummy_data_6()
    # Add 2 more poles
    base_poles.extend([
        {
            "id": 7,
            "poleName": "Paal 7 - Socket 1",
            "status": "Laden",
            "power": 15.8,
            "energy_delivered": 28.3,
            "connected_duration": 107,
            "max_power": 22
        },
        {
            "id": 8,
            "poleName": "Paal 8 - Socket 1",
            "status": "Beschikbaar",
            "power": None,
            "energy_delivered": None,
            "connected_duration": None,
            "max_power": None
        }
    ])
    return base_poles

def get_dummy_data_14():
    """Returns dummy data for 14 charging poles (2 rows: 7+7)"""
    base_poles = get_dummy_data_8()
    # Add 6 more poles to reach 14
    base_poles.extend([
        {
            "id": 9,
            "poleName": "Paal 9 - Socket 1",
            "status": "Laden",
            "power": 9.5,
            "energy_delivered": 15.2,
            "connected_duration": 96,
            "max_power": 11
        },
        {
            "id": 10,
            "poleName": "Paal 10 - Socket 1",
            "status": "Vol",
            "power": None,
            "energy_delivered": 48.6,
            "connected_duration": 138,
            "max_power": None,
            "message": "Auto aangesloten"
        },
        {
            "id": 11,
            "poleName": "Paal 11 - Socket 1",
            "status": "Beschikbaar",
            "power": None,
            "energy_delivered": None,
            "connected_duration": None,
            "max_power": None
        },
        {
            "id": 12,
            "poleName": "Paal 12 - Socket 1",
            "status": "Laden",
            "power": 20.1,
            "energy_delivered": 38.4,
            "connected_duration": 115,
            "max_power": 22
        },
        {
            "id": 13,
            "poleName": "Paal 13 - Socket 1",
            "status": "Laden",
            "power": 6.2,
            "energy_delivered": 10.8,
            "connected_duration": 104,
            "max_power": 11
        },
        {
            "id": 14,
            "poleName": "Paal 14 - Socket 1",
            "status": "Beschikbaar",
            "power": None,
            "energy_delivered": None,
            "connected_duration": None,
            "max_power": None
        }
    ])
    return base_poles

def convert_haystack_value(value):
    """Converteer Haystack types naar Python types"""
    if value is None:
        return None
    
    # Check if it's a Number object
    if hasattr(value, 'val'):
        return value.val
    
    # Check if it's a dict (nested structure)
    if isinstance(value, dict):
        return {k: convert_haystack_value(v) for k, v in value.items()}
    
    # Check if it's a list
    if isinstance(value, list):
        return [convert_haystack_value(item) for item in value]
    
    # Otherwise return as-is (strings, bools, etc)
    return value

def convert_grid_to_json(grid):
    """Converteer Grid naar JSON-vriendelijke structuur"""
    result = []
    
    for row in grid.rows:
        converted_row = {}
        for key, value in row.items():
            converted_row[key] = convert_haystack_value(value)
        result.append(converted_row)
    
    return result

def transform_skyspark_data(skyspark_rows):
    """
    Transform SkySpark data naar ons ChargingPoleData format.
    
    Verwacht dat skyspark_rows een lijst is van dictionaries met de volgende velden.
    Pas deze mapping aan op basis van de werkelijke SkySpark response structuur.
    """
    if not skyspark_rows:
        logger.warning("No rows received from SkySpark")
        return {
            "amountOfPoles": 0,
            "poles": []
        }
    
    poles = []
    
    for idx, row in enumerate(skyspark_rows):
        try:
            # Log de row voor debugging (alleen eerste keer)
            if idx == 0:
                logger.info(f"Sample row structure: {row}")
            
            # Map SkySpark velden naar ons format
            # Probeer verschillende mogelijke veldnamen
            pole_id = (
                row.get("id") or 
                row.get("poleId") or 
                row.get("pole_id") or
                row.get("index") or
                (idx + 1)
            )
            
            # Als id een object is (bijv. ref), probeer de waarde te extraheren
            if isinstance(pole_id, dict) and "val" in pole_id:
                pole_id = pole_id["val"]
            elif hasattr(pole_id, 'val'):
                pole_id = pole_id.val
            
            # Probeer poleName te vinden
            pole_name = (
                row.get("poleName") or 
                row.get("pole_name") or
                row.get("dis") or 
                row.get("name") or 
                row.get("displayName") or
                row.get("display_name") or
                f"Paal {pole_id} - Socket 1"
            )
            
            # Status mapping
            status_raw = (
                row.get("status") or 
                row.get("chargingStatus") or 
                row.get("charging_status") or
                row.get("state") or
                row.get("poleStatus") or
                row.get("pole_status")
            )
            
            # Power mapping
            power = (
                row.get("power") or 
                row.get("currentPower") or 
                row.get("current_power") or
                row.get("kW") or
                row.get("kw") or
                row.get("activePower") or
                row.get("active_power")
            )
            
            # Energy delivered mapping
            energy_delivered = (
                row.get("energy_delivered") or 
                row.get("energyDelivered") or 
                row.get("energy_delivered") or
                row.get("totalEnergy") or 
                row.get("total_energy") or
                row.get("kWh") or
                row.get("kwh") or
                row.get("energy") or
                row.get("totalEnergyDelivered") or
                row.get("total_energy_delivered")
            )
            
            # Connected duration mapping (in minuten)
            connected_duration = (
                row.get("connected_duration") or 
                row.get("connectedDuration") or 
                row.get("connected_duration") or
                row.get("duration") or
                row.get("connectedTime") or
                row.get("connected_time") or
                row.get("sessionDuration") or
                row.get("session_duration")
            )
            
            # Max power mapping
            max_power = (
                row.get("max_power") or 
                row.get("maxPower") or 
                row.get("max_power") or
                row.get("maxkW") or
                row.get("max_kw") or
                row.get("ratedPower") or
                row.get("rated_power")
            )
            
            # Message mapping
            message = (
                row.get("message") or 
                row.get("msg") or
                row.get("statusMessage") or
                row.get("status_message")
            )
            
            # Converteer Haystack Number objecten naar Python floats/ints
            if power is not None and hasattr(power, 'val'):
                power = power.val
            if energy_delivered is not None and hasattr(energy_delivered, 'val'):
                energy_delivered = energy_delivered.val
            if connected_duration is not None and hasattr(connected_duration, 'val'):
                connected_duration = int(connected_duration.val) if connected_duration.val else None
            if max_power is not None and hasattr(max_power, 'val'):
                max_power = int(max_power.val) if max_power.val else None
            
            pole = {
                "id": int(pole_id) if pole_id else (idx + 1),
                "poleName": str(pole_name) if pole_name else f"Paal {idx + 1} - Socket 1",
                "status": map_status(status_raw),
                "power": float(power) if power is not None else None,
                "energy_delivered": float(energy_delivered) if energy_delivered is not None else None,
                "connected_duration": int(connected_duration) if connected_duration is not None else None,
                "max_power": int(max_power) if max_power is not None else None,
                "message": str(message) if message else None
            }
            
            poles.append(pole)
            
        except Exception as e:
            logger.error(f"Error transforming row {idx}: {str(e)}", exc_info=True)
            logger.error(f"Row data: {row}")
            # Voeg een placeholder toe in plaats van te crashen
            poles.append({
                "id": idx + 1,
                "poleName": f"Paal {idx + 1} - Socket 1",
                "status": "Beschikbaar",
                "power": None,
                "energy_delivered": None,
                "connected_duration": None,
                "max_power": None,
                "message": f"Error: {str(e)}"
            })
    
    logger.info(f"Successfully transformed {len(poles)} poles")
    
    return {
        "amountOfPoles": len(poles),
        "poles": poles
    }

def map_status(skyspark_status):
    """
    Map SkySpark status waarden naar onze status waarden.
    Pas deze aan op basis van je werkelijke SkySpark status waarden.
    """
    if not skyspark_status:
        return "Beschikbaar"
    
    status_lower = str(skyspark_status).lower()
    
    # Mogelijke SkySpark status waarden (pas aan op basis van je data)
    if "charging" in status_lower or "laden" in status_lower or "actief" in status_lower:
        return "Laden"
    elif "full" in status_lower or "vol" in status_lower or "complete" in status_lower:
        return "Vol"
    elif "available" in status_lower or "beschikbaar" in status_lower or "free" in status_lower:
        return "Beschikbaar"
    else:
        # Default naar beschikbaar als status onbekend is
        logger.warning(f"Unknown status value: {skyspark_status}, defaulting to 'Beschikbaar'")
        return "Beschikbaar"

def _fetch_skyspark_data_sync():
    """
    Synchronous helper function to fetch SkySpark data.
    This will be run in a thread pool to avoid blocking.
    """
    # Haal SkySpark configuratie op uit config.py
    try:
        config = get_skyspark_config()
        uri = config["uri"]
        username = config["username"]
        password = config["password"]
        axon_expr = config["axon_expr"]
    except ValueError as e:
        logger.error(f"Configuration error: {str(e)}")
        raise
    
    logger.info(f"Connecting to SkySpark at {uri}")
    
    try:
        # Verbinding maken en expressie evalueren
        with open_haxall_client(uri, username, password) as client:
            # Eval methode aanroepen met je Axon functie
            result_grid = client.eval(axon_expr)
            
            # Converteer naar JSON-vriendelijk formaat
            json_data = convert_grid_to_json(result_grid)
            
            logger.info(f"Received {len(json_data)} rows from SkySpark")
            
            # Log eerste row voor debugging
            if json_data and len(json_data) > 0:
                logger.info(f"First row keys: {list(json_data[0].keys())}")
                logger.info(f"First row sample: {json_data[0]}")
            
            # De Axon functie geeft al de juiste structuur terug met 'poles' array
            # Check of de data al in het juiste format is
            if json_data and len(json_data) > 0:
                first_row = json_data[0]
                if "poles" in first_row and "amountOfPoles" in first_row:
                    # Data is al in het juiste format, maar mogelijk nog Haystack objecten
                    # Zorg dat alle waarden correct geconverteerd zijn
                    poles = first_row.get("poles", [])
                    converted_poles = []
                    
                    for pole in poles:
                        converted_pole = {}
                        for key, value in pole.items():
                            converted_value = convert_haystack_value(value)
                            # Zorg dat statusCharging een float is (percentage 0-100)
                            if key == "statusCharging" and converted_value is not None:
                                if hasattr(converted_value, 'val'):
                                    converted_value = converted_value.val
                                converted_value = float(converted_value) if converted_value is not None else None
                            converted_pole[key] = converted_value
                        converted_poles.append(converted_pole)
                    
                    # Zorg dat amountOfPoles correct is
                    amount_of_poles = first_row.get("amountOfPoles")
                    if hasattr(amount_of_poles, 'val'):
                        amount_of_poles = amount_of_poles.val
                    amount_of_poles = int(amount_of_poles) if amount_of_poles else len(converted_poles)
                    
                    logger.info(f"SkySpark data already in correct format, using {amount_of_poles} poles")
                    transformed_data = {
                        "amountOfPoles": amount_of_poles,
                        "poles": converted_poles
                    }
                else:
                    # Oude format, transform nodig
                    logger.info("Transforming SkySpark data from old format")
                    transformed_data = transform_skyspark_data(json_data)
            else:
                logger.warning("No data received from SkySpark")
                transformed_data = {
                    "amountOfPoles": 0,
                    "poles": []
                }
            
            logger.info(f"Transformed to {transformed_data.get('amountOfPoles', 0)} poles")
            
            return (True, transformed_data, None)
    except ValueError as e:
        # Configuration error - don't retry
        error_msg = f"Configuration error: {str(e)}"
        logger.error(error_msg)
        raise
    except Exception as e:
        error_msg = f"Error in _fetch_skyspark_data_sync: {str(e)}"
        logger.error(error_msg, exc_info=True)
        raise Exception(error_msg) from e

async def fetch_skyspark_data():
    """
    Fetches real data from SkySpark API using phable library.
    Runs the sync phable call in a thread pool to avoid blocking.
    
    Returns:
        tuple: (success: bool, data: dict or None, error: str or None)
    """
    try:
        # Run sync phable call in thread pool
        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(None, _fetch_skyspark_data_sync)
        return result
        
    except Exception as e:
        error_msg = f"SkySpark API error: {str(e)} - using fallback data"
        logger.error(error_msg, exc_info=True)
        return (False, None, error_msg)

@app.get("/api/monitoring", response_model=MonitoringResponse)
async def get_monitoring_data(
    source: Optional[Literal["skyspark", "dummy6", "dummy8", "dummy14"]] = Query(
        default="skyspark",
        description="Data source: 'skyspark' for real data, 'dummy6', 'dummy8', or 'dummy14' for test data"
    ),
    force_refresh: bool = Query(
        default=False,
        description="Force refresh from SkySpark API, bypass cache"
    )
):
    """
    Returns monitoring data for charging poles.
    
    Query parameters:
    - source: "skyspark" (default) - tries to fetch from SkySpark API, falls back to dummy6 on error
    - source: "dummy6" - returns dummy data for 6 poles
    - source: "dummy8" - returns dummy data for 8 poles
    - source: "dummy14" - returns dummy data for 14 poles
    """
    
    # Handle dummy data requests
    if source == "dummy6":
        poles = get_dummy_data_6()
        return {
            "timestamp": datetime.now().isoformat(),
            "amountOfPoles": 6,
            "poles": poles,
            "dataSource": "dummy6",
            "error": None
        }
    elif source == "dummy8":
        poles = get_dummy_data_8()
        return {
            "timestamp": datetime.now().isoformat(),
            "amountOfPoles": 8,
            "poles": poles,
            "dataSource": "dummy8",
            "error": None
        }
    elif source == "dummy14":
        poles = get_dummy_data_14()
        return {
            "timestamp": datetime.now().isoformat(),
            "amountOfPoles": 14,
            "poles": poles,
            "dataSource": "dummy14",
            "error": None
        }
    
    # Try to fetch from SkySpark API
    elif source == "skyspark":
        # Check cache first (tenzij force_refresh is True)
        import time
        current_time = time.time()
        
        if (not force_refresh and 
            _skyspark_cache["data"] is not None and 
            _skyspark_cache["timestamp"] is not None and
            (current_time - _skyspark_cache["timestamp"]) < _skyspark_cache["cache_duration_seconds"]):
            # Use cached data
            logger.debug("Using cached SkySpark data")
            cached_data = _skyspark_cache["data"]
            # Zorg dat cached poles ook statusCharging hebben (als het in de cache zit)
            cached_poles = cached_data.get("poles", [])
            return {
                "timestamp": datetime.now().isoformat(),
                "amountOfPoles": cached_data.get("amountOfPoles", 6),
                "poles": cached_poles,
                "dataSource": "skyspark",
                "error": None
            }
        
        # Fetch fresh data from SkySpark
        success, skyspark_data, error_msg = await fetch_skyspark_data()
        
        if success and skyspark_data:
            # Update cache
            _skyspark_cache["data"] = skyspark_data
            _skyspark_cache["timestamp"] = current_time
            
            return {
                "timestamp": datetime.now().isoformat(),
                "amountOfPoles": skyspark_data.get("amountOfPoles", 6),
                "poles": skyspark_data.get("poles", []),
                "dataSource": "skyspark",
                "error": None
            }
        else:
            # Fallback to dummy6 on error
            logger.warning(f"SkySpark API failed, using dummy6 fallback: {error_msg}")
            poles = get_dummy_data_6()
            return {
                "timestamp": datetime.now().isoformat(),
                "amountOfPoles": 6,
                "poles": poles,
                "dataSource": "dummy6",
                "error": error_msg
            }
    
    # Should not reach here, but just in case
    poles = get_dummy_data_6()
    return {
        "timestamp": datetime.now().isoformat(),
        "amountOfPoles": 6,
        "poles": poles,
        "dataSource": "dummy6",
        "error": "Invalid source parameter"
    }

# Serve static files from frontend build (production mode)
# This must be AFTER all API routes
if frontend_dist_path.exists():
    # Mount static assets
    app.mount("/assets", StaticFiles(directory=str(frontend_dist_path / "assets")), name="assets")
    
    # Serve static files (like logo)
    @app.get("/{filename}")
    async def serve_static_file(filename: str):
        # Don't serve API routes
        if filename.startswith("api/"):
            raise HTTPException(status_code=404, detail="Not found")
        
        file_path = frontend_dist_path / filename
        if file_path.exists() and file_path.is_file():
            return FileResponse(str(file_path))
        
        # Fallback to index.html for SPA routing (React Router, etc.)
        index_path = frontend_dist_path / "index.html"
        if index_path.exists():
            return FileResponse(str(index_path))
        
        raise HTTPException(status_code=404, detail="Not found")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

