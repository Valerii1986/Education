import pytest
@pytest.fixture
def demo():
    print("A")
    yield
    print("B")

def test_one(demo):
    print("1")

def test_two(demo):
    print("2")
