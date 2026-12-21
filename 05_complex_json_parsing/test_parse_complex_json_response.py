import pytest
import json
from pathlib import Path
json_filepath = Path(__file__).with_name("complex.json") #Using this instead of the one below makes sure it finds complex.json even if you click Run from the root project folder!
# json_filepath = Path("complex.json")
#read_json_response = None


@pytest.fixture(autouse=True)
def load_json_fixture(request):
    # global read_json_response #You can use this when it's not a pytest fixture and all or even make the function have a return statement.
    with open(json_filepath, "r") as file:
        #read_json = file.read() # This reads te json file and makes it a json string
        request.cls.read_json_response = json.load(file) # This reads the json file and converts it to a Python dictionary
        # print(request.cls.read_json_response)


class TestParseComplexJSONResponse:
    def test_user_details_validation(self):
        assert self.read_json_response["status"] == "success", "wrong status code"
        print(self.read_json_response["status"])

        user_details = self.read_json_response["data"]["userDetails"]
        assert user_details["id"] == 12345, "Wrong id"
        assert user_details["name"] == "John Doe", "Wrong name"
        assert user_details["email"] == "john.doe@example.com", "Wrong email"

        home_phone = user_details["phoneNumbers"]
        assert home_phone[0]["type"] == "home", "Wrong number type"
        assert home_phone[0]["number"] == "123-456-7890", "Wrong number"

        geo_location = user_details["address"]["geo"]
        assert geo_location["latitude"] == 39.7817, "Wrong latitude"
        assert geo_location["longitude"] == -89.6501, "Wrong longitude"

        preferences = user_details["preferences"]
        assert preferences["notifications"] is True, "Expected notifications to be true"
        assert preferences["theme"] == "dark", "Wrong theme"




    def test_recent_orders_validation(self):
        recent_orders = self.read_json_response["data"]["recentOrders"]
        assert len(recent_orders) == 2, "Order incomplete"
        assert recent_orders[0]["orderId"] == 101, "Wrong order Id"
        assert recent_orders[0]["totalAmount"] == 1226.49, "Wrong total amount"
        assert recent_orders[0]["items"][1]["name"] == "Mouse", "Wrong name"
        assert recent_orders[0]["items"][1]["price"] == 25.50, "Wrong price"
        assert recent_orders[1]["items"][0]["name"] == "Smartphone", "Wrong order"
        assert recent_orders[1]["items"][0]["price"] == 799.99, "Wrong price"



    def test_preference_and_metadata_validation(self):
        user_language_preferences = self.read_json_response["data"]["userDetails"]["preferences"]["languages"]
        assert len(user_language_preferences)  == 3, "languages should be 3"
        assert user_language_preferences[0] == "English", "Language should be English"
        assert user_language_preferences[1] == "Spanish", "Language should be Spanish"
        assert user_language_preferences[2] == "French", "Language should be French"

        metadata = self.read_json_response["meta"]
        assert metadata["requestId"] == "abc123xyz", "Wrong request id."
        assert metadata["responseTimeMs"] < 300, "Response time mismatch"


