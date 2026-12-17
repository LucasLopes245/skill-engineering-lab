from src.orders import create_order

def test_create():
    assert create_order(["item"])["status"] == "open"
