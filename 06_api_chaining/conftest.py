import requests
import pytest
from faker import Faker
from dotenv import load_dotenv
import json
import os
load_dotenv()


BASE_URL = "https://gorest.co.in/public/v3/users"
TOKEN = os.getenv("GorestBearerToken")
HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json",
}
faker = Faker()

@pytest.fixture(scope="session", autouse=True)
def create_user():
    request_payload = {
        "name" : faker.name(),
        "email" : faker.safe_email()
    }
    req = requests.post(BASE_URL, json=request_payload, headers=HEADERS)
    assert req.status_code == 201, "Wrong status code"
    response = req.json()
    print(response)
    user_id = response["id"]
    assert user_id, "USER_ID is not generated"
    print("\nCreate Response\n", json.dumps(response, indent=4), "\n", user_id)
    yield user_id
    req = requests.delete(f"{BASE_URL}/{user_id}", headers=HEADERS)
    assert req.status_code == 204, "Wrong status code"
    print("COMPLETED!")