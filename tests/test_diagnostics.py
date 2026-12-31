
from app.diagnostics import analyze_incident


def test_high_cpu_incident():

    description = "Payment service is experiencing high CPU utilization"

    result = analyze_incident(description)

    assert result["detected_issue"] == "High CPU utilization"
    assert result["severity"] == "High"


def test_high_memory_incident():

    description = "Application pod is experiencing high memory utilization"

    result = analyze_incident(description)

    assert result["detected_issue"] == "High memory utilization"
    assert result["severity"] == "High"


def test_crashloopbackoff_incident():

    description = "Payment pod is failing with CrashLoopBackOff"

    result = analyze_incident(description)

    assert result["detected_issue"] == "Kubernetes pod crash"
    assert result["severity"] == "High"


def test_imagepullbackoff_incident():

    description = "Kubernetes deployment has ImagePullBackOff"

    result = analyze_incident(description)

    assert result["detected_issue"] == "Container image pull failure"
    assert result["severity"] == "Medium"


from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_endpoint():

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_incident_analysis_endpoint():

    response = client.post(
        "/incidents/analyze",
        json={
            "description": "Payment service is experiencing high CPU utilization"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "analyzed"
    assert data["analysis"]["detected_issue"] == "High CPU utilization"
