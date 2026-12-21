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


def test_get_user_details(self, user_id):
    user_id = create_user
    req = requests.get(f"{BASE_URL}/{user_id}", headers=HEADERS)
    assert req.status_code == 200, "Wrong status code"
    response = req.json()
    print("\nGET Response\n", json.dumps(response, indent=4))
