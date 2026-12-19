import requests
import pytest
from dotenv import load_dotenv
import os
load_dotenv()

user_id = None
HEADERS = {
    "x-api-key" : os.getenv("reqresAPIkey"),
    "Content-Type" : "application/json"
}
@pytest.mark.order(1)
def test_get_user():
    res = requests.get("https://reqres.in/api/users?page=2", headers=HEADERS)
    print(res.json(), res.status_code) # TYPICALLY THIS IS WHERE I WILL STOP UNDER NORMAL PYTHON REQUEST
    #THE remaining things below deals with pytesting and validations
    assert res.status_code == 200, "wrong_status"
    assert res.headers["Content-Type"] == "application/json; charset=utf-8", "Wrong content"
    assert res.elapsed.total_seconds() < 2 , "Too slow"
    assert "email" in res.text, "Email not found"

@pytest.mark.order(2)
def test_create_user():
    global user_id
    payload = {"name" : "Loni", "job" : "Secops Engineer"}
    res = requests.post("https://reqres.in/api/users", headers=HEADERS, json=payload) # This is typically where a normal python requests stops
    # All other thing below deals with testing and Validations
    assert res.status_code == 201, "wrong_status"
    assert res.headers["Content-Type"] == "application/json; charset=utf-8", "Wrong content"
    assert res.elapsed.total_seconds() < 2, "Too slow"
    data = res.json()
    assert data.get("name") == "Loni", "Name Mismatch"
    assert data.get("job") == "Secops Engineer", "Job Mismatch"
    assert "id" in data, "ID Missing"
    user_id = data["id"]

@pytest.mark.order(3)
@pytest.mark.dependency(depends=["test_create_user"])
def test_update_user():
    payload = {"name": "Loni", "job" : "Senior Secops Engineer"}
    res = requests.put(f"https://reqres.in/api/users/{user_id}", json=payload, headers=HEADERS)
    assert res.status_code == 200, "wrong_status"
    assert res.headers["Content-Type"] == "application/json; charset=utf-8", "Wrong content"
    assert res.elapsed.total_seconds() < 2, "Too slow"
    data = res.json()
    assert data.get("name") == "Loni", "Name Mismatch"
    assert data.get("job") == "Senior Secops Engineer", "Job Mismatch"
    assert "updatedAt" in data, "Missing update info"
    print(data)

@pytest.mark.order(4)
@pytest.mark.dependency(depends=["test_create_user"])
def test_delete_user():
    res = requests.delete(f"https://reqres.in/api/users/{user_id}", headers=HEADERS)
    assert res.status_code == 204, "wrong_status"
    assert res.elapsed.total_seconds() < 2, "Too slow"
    data = res.text
    assert data == "", "Response not empty"
    print("User deleted successfully")


