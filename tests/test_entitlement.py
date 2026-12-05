from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_create_entitlement():
    input = {
        "id": 1,
        "orderNumber": "12345"
    }
    response =client.post("/entitlement",json=input)

    assert response.status_code == 200
    assert response.json() == input

