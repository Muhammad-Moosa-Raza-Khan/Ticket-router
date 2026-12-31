from fastapi.testclient import TestClient
from main import app
client = TestClient(app)

def test_refund_message():
    response = client.post("/route",json={"message" : "Where is my refund?"})
    assert response.json()["route"] == "refunds"

def test_card_message():
    response = client.post("/route",json={"message" : "Where is my card?"})
    assert response.json()["route"] == "cards"

def test_cash_message():
    response = client.post("/route",json={"message" : "Where is my cash?"})
    assert response.json()["route"] == "cash"

def test_debit_message():
    response = client.post("/route",json={"message" : "my account was debited"})
    assert response.json()["route"] == "debit"

def test_empty_message_is_rejected():
    reponse = client.post("/route", json = {"message": ""})
    assert reponse.status_code == 422
