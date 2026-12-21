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


class TestUpdateUser:
    def test_update_user(self,create_user):
        user_id = create_user
        request_payload = {
            "name": "Loni",
            "email": "loni@spacexsi.tesla.org"
        }
        req = requests.patch(f"{BASE_URL}/{user_id}", json=request_payload, headers=HEADERS)
        assert req.status_code == 200, "Wrong status code"
        response = req.json()
        print(response)
        print("\nUpdated Response\n", json.dumps(response, indent=4))