import requests

class TestCookies:
    def test_cookies_in_response(self):
        url = "https://www.google.com"
        req = requests.get(url)
        assert req.status_code == 200, "Wrong status code"
        all_cookies = req.cookies
        print(all_cookies)
        assert "AEC" in all_cookies, "AEC not found"
        assert all_cookies.get("AEC") is not None, "AEC is None"

        #cookies are dictionaries and can be extracted as such
        cookies_value = all_cookies.get("AEC")
        print("Cookie value: ",cookies_value)

        #IF YOU WANNA ITERATE THROUGH EACH AND EVERY COOKIES ANDHEN PRINT
        for key, value in all_cookies.items():
            print(f"{key} : {value}")

        # If you want the cookies to be displayed in a clean dictionary format you do:
        print(all_cookies.get_dict())

