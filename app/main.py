
from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime, timezone
from fastapi.responses import FileResponse
from pathlib import Path
from app.diagnostics import analyze_incident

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
def analyze_incident_endpoint(incident: IncidentRequest):

    description = incident.description

    diagnosis = analyze_incident(description)

    return {
        "incident": description,
        "status": "analyzed",
        "analysis": diagnosis,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }