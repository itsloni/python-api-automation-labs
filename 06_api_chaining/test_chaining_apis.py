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
ID = None
class TestChainingAPIs:
    user_id = None
    @pytest.mark.dependency(name="create")
    def test_create_user(self):
        request_payload = {
            "name" : faker.name(),
            "email" : faker.safe_email()
        }
        req = requests.post(BASE_URL, json=request_payload, headers=HEADERS)
        assert req.status_code == 201, "Wrong status code"
        response = req.json()
        print(response)
        TestChainingAPIs.user_id = response["id"]
        assert TestChainingAPIs.user_id, "USER_ID is not generated"
        print("\nCreate Response\n", json.dumps(response, indent=4), "\n", TestChainingAPIs.user_id)

    @pytest.mark.dependency(depends=["create"])
    def test_get_user_details(self):
        req = requests.get(f"{BASE_URL}/{TestChainingAPIs.user_id}", headers=HEADERS)
        assert req.status_code == 200, "Wrong status code"
        response = req.json()
        print("\nGET Response\n", json.dumps(response, indent=4))

    def test_update_user(self):
        request_payload = {
            "name" : "Loni",
            "email" : "loni@spacexsi.tesla.org"
        }
        req = requests.patch(f"{BASE_URL}/{TestChainingAPIs.user_id}", json=request_payload, headers=HEADERS)
        assert req.status_code == 200, "Wrong status code"
        response = req.json()
        print(response)
        print("\nUpdated Response\n", json.dumps(response, indent=4))

    def test_delete_user(self):
        req = requests.delete(f"{BASE_URL}/{TestChainingAPIs.user_id}", headers=HEADERS)
        assert req.status_code == 204, "Wrong status code"

