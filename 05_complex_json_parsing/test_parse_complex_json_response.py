import pytest
import json
from pathlib import Path
json_filepath = Path("complex.json")

@pytest.fixture(autouse=True)
def load_json_fixture():
    with open(json_filepath, "r") as file:
        #read_json = file.read() # This reads te json file and makes it a json string
        read_json = json.load(file) # This reads the json file and converts it to a Python dictionary
        print(read_json)

class TestParseComplexJSONResponse:
    def test_user_details_validation(self):
