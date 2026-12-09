from fastapi.testclient import TestClient
from backend.app.main import app

#instead of setting up live server all the time,
#we can use a test client to simulate http requests

client = TestClient()

#check to see that api is alive
def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "SIFT's backend is running!" #expected welcome msg
    }

#requests not authenticated blocked from workspaces
def test_workspaces_requires_auth():
    response = client.get("/workspaces")
    assert response.status_code in (401, 403)
    #if 401 unauthorized, if 403 forbidden

#requests not authenticated blocked from workspaces
def test_create_workspace_requires_auth():
    response = client.post("/workspaces", json={
        "name": "Test Board"
    })
    assert response.status_code in (401, 403)