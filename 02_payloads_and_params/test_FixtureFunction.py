import pytest

@pytest.fixture() # This is how u create a fixture function
def setup():
    print("Launching the Browser")
    yield # This yield is what is used to demarcate a setup step above it and a teardown step below it
    print("closing")


class TestClass:
    def test_Login(self, setup):
        print("This is Login Test")
    def test_Search(self, setup):
        print("This is search Test")