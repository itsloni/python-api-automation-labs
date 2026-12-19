# TYPES OF REQUESTS AUTHENTICATION:
# The main types of requests library authentication is:
# 1.) basic or pre-basic preemptive authentication.
# 2.) Digest authentication.
# 3.) Bearer token authentication.
# 4.) OAuth2 authentication.
# 5.) API key authentication.
import requests

# 1.) basic or pre-basic preemptive authentication.
class TestAuthentication:
    def test_basic_auth(self):
        req = requests.get("https://postman-echo.com/basic-auth", auth=("postman", "password"))
        assert req.status_code == 200, "wrong Status Code"
        response = req.json()
        print(response)
        assert response["authentication"] == "True", "Wrong Authentication"