from faker import Faker

class TestFakeDataGeneration:
    def test_fake_data_generation(self):
        faker = Faker()
        fullname = faker.name()
        firstname = faker.first_name()
        lastname = faker.last_name()
        email = faker.safe_email()
        password = faker.password(length=10)
        phone_number = faker.phone_number()
