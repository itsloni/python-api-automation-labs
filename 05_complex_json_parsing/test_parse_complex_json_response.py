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







    # def test_recent_orders_validation(self):
    #
    #
# def test_preference_and_metadata_validation(self):

