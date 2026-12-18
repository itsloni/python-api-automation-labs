import pytest
import requests
import json

student_id = None
BASE_URL = "http://localhost:3000/students"
HEADERS = {"Content-Type": "application/json"}


def test_CreateStudentUsingDictionary(): #NOTE THIS STYLE BELOW IS FOR WHEN YOU REQUEST BODY IS IN DICTIONARY FORMAT!
    global student_id
    request_body_payload = {
        "name": "Lonimi",
        "location" : "Canada",
        "phone" : "+108389978",
        "course" : ["python", "javascript", "golang"]
    }
    res = requests.post(BASE_URL, headers=HEADERS, json=request_body_payload) #Okay, so you can pass your request payload as. JSON or data.
    # Now, if you're using JSON. you do not need to you do not need to add the headers parameter if the headers only contain the content type, because
    # JSON automatically falls under that content type. However, if you're using the data, so you're using data equals to your request payload, then
    # and only then do you use headers. Because you need to specify the content type. However, it is safe in general to always have your headers because,
    # you know, sometimes your headers is not just the content type, but your headers is also the authentication key or the validation key.
    # And note, whenever you're using data, ensure you use the json.dumps. Why? Because it must always convert the data or the Python dictionary to a
    # JSON string, and that is what the dumps does. It converts it from a Python dictionary to a JSON string whenever you're using data instead of JSON parameter.
    # ------->res = requests.post(BASE_URL, data=json.dumps(request_body_payload), headers=HEADERS) # So you see how "data" parameter uses 'json.dumps'
    assert res.status_code == 201, "Response not created"
    data = res.json()
    assert data["name"] == "Lonimi", "Name is not correct"
    assert data["location"] == "Canada", "Location is not correct"
    assert data["phone"] == "+108389978"
    assert data["course"][0] == "python", "Course 1 should be python"
    assert data["course"][1] == "javascript", "Course 2 should be javascript"
    assert data["course"][2] == "golang", "Course 3 should be golang"
    student_id = data["id"]
    print(data)


#PYTHON CUSTOM CLASS
# THIS STYLE BELOW IF THE PYTHON CUSTOM CLASS REQUEST PAYLOAD FORMAT . YOU SIMPLY CREATE A CLASS WITH AN ATRRIBUTE OF THE PAYLOAD AND THEN YOU USE "__dict__" to convert it to a python dictionary which you'll then use as the payload
# Note everything below here from line 41 to 50 will be inside their own test function like line 10 to 35
class Student:
    def __init__(self, name, location, phone, courses):
        self.name = name
        self.location = location
        self.phone = phone
        self.courses = courses

student = Student("Lonimi", "USA", "108389933", ["python, javascript, golang"])
# Then you convert it to a dictionary to be used as a payload using "__dict__"
request_body_payload2 = student.__dict__ # This is the equivalent of the student variable in line 48 but just as a dictionary to be used in the requests call.


# PYTHON DATACLASS AND PYTHON CUSTOM CLASS ARE THE SAME DATA CLASS IS ONLY USED TO STORE ONLY THE DATA.
# when using python dataclass you need to import it form dataclasses as shown below.
from dataclasses import dataclass
# Note everything below here will be inside their own test function like line 10 to 35
@dataclass
class Student2:
        name: str
        location: str
        phone: str
        courses: list

student2 = Student2("Lonimi", "USA", "108389933", ["python, javascript, golang"])
request_body_payload3 = student2.__dict__



# NOTE : NOW THE FINAL REQUEST PAYLOAD FORMAT IS TEH EXTERNAL JSON FILE METHOD AND THE FILE WE'RE USING IS THE BODY.JSON FILE
# FIRST WE NEED TO READ THE FILE AND TO DO THAT WE NEED TO OPEN IT FIRST SO :

# Note: this is code from 73 to 74 must be put inside the function just like the way request_body_payload is put inside the function from line 10 to 35
with open("body.json", "r") as file:
    request_body = json.load(file) # This reads the json file and converts it to a python dict





