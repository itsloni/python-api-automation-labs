import requests
import json

class TestHeaders:
    def test_headers_in_response(self):
        url = "https://www.google.com"
        req = requests.get(url)
        assert req.status_code == 200, "Wrong status code"
        all_headers = req.headers

        print(all_headers)

