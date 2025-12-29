from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

# CORS middleware to allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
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
    message: str | None = None

class MonitoringResponse(BaseModel):
    timestamp: str
    amountOfPoles: int
    poles: List[ChargingPoleData]

@app.get("/")
def read_root():
    return {"message": "Laadpaal Monitoring API"}

@app.get("/api/monitoring", response_model=MonitoringResponse)
def get_monitoring_data():
    """
    Returns dummy data for 6 charging poles (1 row)
    """
    poles = [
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
    
    return {
        "timestamp": datetime.now().isoformat(),
        "amountOfPoles": 6,
        "poles": poles
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

