from fastapi.testclient import TestClient

from realestate_ai_crm.api import app


def test_api_contract() -> None:
    client = TestClient(app)

    assert client.get("/health").json()["status"] == "healthy"
    capabilities = client.get("/capabilities").json()["capabilities"]
    assert len(capabilities) >= 5

    response = client.post("/analyze", json={"text": "Lead wants 3BHK in Pune under 90 lakh near metro, urgent follow up"}).json()
    assert response["findings"]
    assert response["overall_score"] >= 0
