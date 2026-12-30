
from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime, timezone
from fastapi.responses import FileResponse
from pathlib import Path

class IncidentRequest(BaseModel):
    description: str

app = FastAPI(
    title="AI DevSecOps Incident Platform",
    description="Cloud-native application monitoring and incident analysis",
    version="1.0.0"
)



@app.get("/")
def home():
    return FileResponse(
        Path(__file__).parent / "static" / "index.html"
    )


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "incident-platform",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }



@app.post("/incidents/analyze")
def analyze_incident(incident: IncidentRequest):

    description = incident.description

    return {
        "incident": description,
        "status": "received",
        "analysis": "Incident received. Diagnostic analysis will be performed.",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }