import requests
import pytest
import os
from dotenv import load_dotenv

load_dotenv()
access_token = None


def generate_token():
    global access_token
    client_id = os.getenv("SpotifyCLIENT_ID")
    client_secret = os.getenv("SpotifyCLIENT_SECRET")
    token_url = "https://accounts.spotify.com/api/token"
    headers = {
        "Content-Type": "application/x-www-form-urlencoded"
    }
    form_data = {
        "grant_type": "client_credentials",
        "client_id": client_id,
        "client_secret": client_secret,
    }

    req = requests.post(token_url, data=form_data, headers=headers)
    assert req.status_code == 200, "Wrong Code"  # It should be 201 BUT this is an edge case where we aren't creating a
    # resource but actually try to get an access token even though its a post request.
    data = req.json()
    access_token = data["access_token"]
    print(access_token)
    print(data)

generate_token()