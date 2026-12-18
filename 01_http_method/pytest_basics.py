import pytest # YOU TYPICALLY DO THIS WHEN YOU WANT TO SPECIFY A FEATURE OF PYTEST CAUSE NORMALLY PYTEST RUNS IN THE BACKGROUND

# class TestNewClass:
#
#     def test_method1(self):
#         print("This is method 1")
#     def test_method2(self):
#         print("This is method 2")

@pytest.mark.dependency()
@pytest.mark.order(1) # This literally is a feature to specify the order of how control the order of execution
def test_open_app():
    print("App Open")

@pytest.mark.order(depends=["test_login"])
@pytest.mark.order(3)
def test_dashboard():
    print("Dashboard Loaded")

@pytest.mark.dependency(depends=["test_open_app"])
@pytest.mark.order(2)
def test_login():
    print("Login Successful")