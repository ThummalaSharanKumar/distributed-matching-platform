from decimal import Decimal

from src.models import Order, Side
from src.orderbook import OrderBook


def test_no_match_when_prices_dont_cross():
    book = OrderBook()

    book.add_order(
        Order(
            side=Side.SELL,
            price=Decimal("102"),
            quantity=10,
        )
    )

    trades = book.add_order(
        Order(
            side=Side.BUY,
            price=Decimal("101"),
            quantity=10,
        )
    )

    assert len(trades) == 0
    assert book.best_bid == Decimal("101")
    assert book.best_ask == Decimal("102")

def test_exact_match():
    book = OrderBook()

    book.add_order(
        Order(
            side=Side.SELL,
            price=Decimal("100"),
            quantity=10,
        )
    )

    trades = book.add_order(
        Order(
            side=Side.BUY,
            price=Decimal("100"),
            quantity=10,
        )
    )

    assert len(trades) == 1

    trade = trades[0]

    assert trade.price == Decimal("100")
    assert trade.quantity == 10

    assert book.best_bid is None
    assert book.best_ask is None

def test_partial_fill_leaves_remainder_on_book():
    book = OrderBook()

    book.add_order(
        Order(
            side=Side.SELL,
            price=Decimal("100"),
            quantity=5,
        )
    )

    trades = book.add_order(
        Order(
            side=Side.BUY,
            price=Decimal("100"),
            quantity=10,
        )
    )

    assert len(trades) == 1
    assert trades[0].quantity == 5

    # Remaining BUY quantity (5) should now rest on the book
    assert book.best_bid == Decimal("100")
    assert book.best_ask is None

def test_price_time_priority_same_price():
    book = OrderBook()

    first = Order(
        side=Side.BUY,
        price=Decimal("100"),
        quantity=5,
    )

    second = Order(
        side=Side.BUY,
        price=Decimal("100"),
        quantity=5,
    )

    book.add_order(first)
    book.add_order(second)

    trades = book.add_order(
        Order(
            side=Side.SELL,
            price=Decimal("100"),
            quantity=5,
        )
    )

    assert len(trades) == 1
    assert trades[0].buy_order_id == first.order_id

def test_best_price_priority():
    book = OrderBook()

    book.add_order(
        Order(
            side=Side.BUY,
            price=Decimal("99"),
            quantity=10,
        )
    )

    book.add_order(
        Order(
            side=Side.BUY,
            price=Decimal("101"),
            quantity=10,
        )
    )

    trades = book.add_order(
        Order(
            side=Side.SELL,
            price=Decimal("99"),
            quantity=10,
        )
    )

    assert len(trades) == 1
    assert trades[0].price == Decimal("101")

def test_cancel_removes_order():
    book = OrderBook()

    order = Order(
        side=Side.BUY,
        price=Decimal("100"),
        quantity=10,
    )

    book.add_order(order)

    assert book.cancel_order(order.order_id) is True
    assert book.best_bid is None

    