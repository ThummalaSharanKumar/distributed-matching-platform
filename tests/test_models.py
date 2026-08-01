import pytest

from decimal import Decimal

from src.models import (
    Order,
    Trade,
    Side,
    OrderStatus,
)

def test_create_order():
    order = Order(
        side=Side.BUY,
        price=Decimal("100"),
        quantity=100,
    )
    assert order.side == Side.BUY
    assert order.quantity == 100
    assert order.remaining_quantity == 100
    assert order.status == OrderStatus.NEW
    assert order.order_id is not None
    assert order.created_at is not None

def test_partial_fill():
    order = Order(
        side=Side.BUY,
        price=Decimal("100"),
        quantity=100,
    )

    order.fill(40)

    assert order.quantity == 100
    assert order.remaining_quantity == 60
    assert order.status == OrderStatus.PARTIALLY_FILLED

def test_complete_fill():
    order = Order(
        side=Side.BUY,
        price=Decimal("100"),
        quantity=100,
    )

    order.fill(100)

    assert order.quantity == 100
    assert order.side == Side.BUY
    assert order.remaining_quantity == 0
    assert order.status == OrderStatus.FILLED

def test_negative_fill_quantity():
    order = Order(
        side=Side.BUY,
        price=Decimal("100"),
        quantity=100,
    )

    with pytest.raises(ValueError):
        order.fill(-5)

    assert order.remaining_quantity == 100
    assert order.status == OrderStatus.NEW

def test_fill_more_than_remaining_quantity():
    order = Order(
        side=Side.BUY,
        price=Decimal("100"),
        quantity=100,
    )

    order.fill(40)

    with pytest.raises(ValueError):
        order.fill(80)

    assert order.remaining_quantity == 60
    assert order.status == OrderStatus.PARTIALLY_FILLED

def test_fill_cancelled_order():
    order = Order(
        side=Side.BUY,
        price=Decimal("100"),
        quantity=100,
    )

    order.cancel()

    with pytest.raises(ValueError):
        order.fill(10)

    assert order.status == OrderStatus.CANCELLED
    assert order.remaining_quantity == 100

def test_cancel_order():
    order = Order(
        side=Side.BUY,
        price=Decimal("100"),
        quantity=100,
    )

    result = order.cancel()

    assert result is True
    assert order.status == OrderStatus.CANCELLED
    assert order.remaining_quantity == 100

def test_cancel_already_cancelled_order():
    order = Order(
        side=Side.BUY,
        price=Decimal("100"),
        quantity=100,
    )

    order.cancel()

    result = order.cancel()

    assert result is False
    assert order.status == OrderStatus.CANCELLED
    assert order.remaining_quantity == 100