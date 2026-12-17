from fastapi.testclient import TestClient
from app.main import app


def test_health_and_dashboard():
    with TestClient(app) as client:
        res = client.get("/health")
        assert res.status_code == 200
        assert res.json()["status"] == "ok"

        dash = client.get("/api/dashboard")
        assert dash.status_code == 200
        assert "members" in dash.json()["counts"]


def test_crud_members():
    with TestClient(app) as client:
        payload = {'member_id': 'IP-M-101', 'full_name': 'Arjun Khanna', 'plan': 'Annual Pro', 'expiry_date': '2027-06-15', 'fee_paid': 18000, 'status': 'Active'}
        created = client.post("/api/members", json=payload)
        assert created.status_code == 201
        item_id = created.json()["id"]

        listed = client.get("/api/members")
        assert listed.status_code == 200
        assert any(r["id"] == item_id for r in listed.json())

        deleted = client.delete(f"/api/members/{item_id}")
        assert deleted.status_code == 204
