from fastapi.testclient import TestClient

from src.api import app


client = TestClient(app)


def test_submit_and_match():
    client.post(
        "/orders",
        json={
            "side": "SELL",
            "price": "100.00",
            "quantity": 10,
        },
    )

    response = client.post(
        "/orders",
        json={
            "side": "BUY",
            "price": "100.00",
            "quantity": 10,
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "FILLED"
    assert data["remaining_quantity"] == 0
    assert data["trades_generated"] == 1


def test_cancel_nonexistent_order():
    response = client.delete(
        "/orders/fake-id-that-does-not-exist"
    )

    assert response.status_code == 404