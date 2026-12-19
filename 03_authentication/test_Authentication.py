# TYPES OF REQUESTS AUTHENTICATION:
# The main types of requests library authentication is:
# 1.) basic or pre-basic preemptive authentication.
# 2.) Digest authentication.
# 3.) Bearer token authentication.
# 4.) OAuth2 authentication.
# 5.) API key authentication.
import requests
import os
from dotenv import load_dotenv
load_dotenv()
from requests.auth import HTTPDigestAuth # This class attaches a digest authentication to the http request
class TestAuthentication:
    # 1.) basic or pre-basic preemptive authentication.
    def test_basic_auth(self):
        req = requests.get("https://postman-echo.com/basic-auth", auth=("postman", "password"))
        assert req.status_code == 200, "wrong Status Code"
        response = req.json()
        print(response)
        assert response["authenticated"] == True, "Wrong Authentication"

    # 2.) Digest authentication.
    def test_digest_auth(self):
        # Now here because we're using Digest auth we need to import the HTTPDigestAuth class.
        # This class attaches a Digest authentication to the http request below:
        req = requests.get("https://postman-echo.com/digest-auth", auth=HTTPDigestAuth("postman", "password"),)
        assert req.status_code == 200, "wrong Status Code"
        response = req.json()
        print(response)
        assert response["authenticated"] == True, "Wrong Authentication"

    def test_bearer_token_auth(self):
        HEADERS = {
            "Authorization" : f"Bearer {os.getenv("DummyGitBearerHubToken")}"
        }
        req = requests.get("https://api.github.com/user/repos", headers=HEADERS)
        assert req.status_code == 200, "wrong status code"
        response = req.json()
        print(response)

    def test_api_key_auth(self):
        query_params = {
            "appid" : f"{os.getenv("openweatherAPIKey")}"
        }
        req = requests.get("https://api.openweathermap.org/data/2.5/weather?q=calgary", params=query_params)
        assert req.status_code == 200, "wrong status code"
        response = req.json()
        print(response)

    def test_oauth2(self):
        HEADERS = {

        }








