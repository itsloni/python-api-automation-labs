import pytest
import requests
import json

student_id = None
BASE_URL = "http://localhost:3000/students"
HEADERS = {"Content-Type": "application/json"}

def test_CreateStudentUsingDictionary(): #NOTE THIS STYLE BELOW IS FOR WHEN YOU REQUEST BODY IS IN DICTIONARY FORMAT!
    global student_id
    request_body_payload = {
        "name": "itsloni",
        "location" : "USA",
        "phone" : "+108389978",
        "course" : ["python", "javascript", "golang"]
    }
    res = requests.post(BASE_URL, headers=HEADERS, json=request_body_payload)
    assert res.status_code == 201, "Response not created"
    data = res.json()
    assert data["name"] == "itsloni", "Name is not correct"
    assert data["location"] == "USA", "Location is not correct"
    assert data["phone"] == "+108389978"
    assert data["course"][0] == "python", "Course 1 should be python"
    assert data["course"][1] == "javascript", "Course 2 should be javascript"
    assert data["course"][2] == "golang", "Course 3 should be golang"
    student_id = data["id"]
    print(data)


@pytest.fixture(autouse=True)
def delete_student():
    yield
    res = requests.delete(f"{BASE_URL}/{student_id}", headers=HEADERS)
    assert res.status_code == 200, "Wrong statsus code"
    print(res.json())
    print("student deleted")
