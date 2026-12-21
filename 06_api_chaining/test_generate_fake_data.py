from faker import Faker
import os
from dotenv import load_dotenv
load_dotenv()
import requests
headers = {
    "x-api-key" : f"Bearer {os.getenv("GorestBearerToken")}",
    "Content-Type" : "application/json"
}
request_body = {
    "name" : fullname,
    "email" : email
}
create_user = requests.post("https://gorest.co.in/public/v3", headers=headers, json=request_body)
print(create_user.json())


class TestFakeDataGeneration:
    def test_fake_data_generation(self):
        faker = Faker()
        fullname = faker.name()
        firstname = faker.first_name()
        lastname = faker.last_name()
        email = faker.safe_email()
        password = faker.password(length=10)
        phone_number = faker.phone_number()
