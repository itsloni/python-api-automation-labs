
import requests
import pytest
import json
import os
from dotenv import load_dotenv
load_dotenv()
access_token = None

@pytest.fixture(scope="session", autouse=True)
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
    assert req.status_code == 200, "Wrong Code" # It should be 201 BUT this is an edge case where we aren't creating a
    # resource but actually try to get an access token even though it's a post request.
    data = req.json()
    access_token = data["access_token"]


class TestOAuth2SpotifyAPI:
    def test_get_raye_this_music_may_contain_hope_album(self):
        query_strings = {
            "market" : "NG",
            "limit" : 40
        }
        headers = {
            "Authorization": f"Bearer {access_token}"
        }
        req = requests.get("https://api.spotify.com/v1/albums/3ZN01xzenGMhWHdC5kfAe9/tracks", headers=headers, params=query_strings)
        assert req.status_code == 200, "Wrong Code"
        album = req.json()
        #print(json.dumps(album, indent=4))
        for songs in album["items"]:
            print(songs["name"], songs["track_number"])
        # print(json.dumps(album["items"]["name"], indent=4))
        # print(json.dumps(album["items"]["track_number"], indent=4))