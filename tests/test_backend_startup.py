"""
Backend Startup & Health Check Verification Tests
"""

def test_backend_health_check(client):
    """Verifies backend health check endpoint returns 200 OK and valid status."""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["app_name"] == "ArogyaGraph AI"
    assert "version" in data
