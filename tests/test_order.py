import pytest

from mercury.book.order import Order, OrderType, Side


def test_limit_order_initializes_remaining_quantity() -> None:
    order = Order(
        order_id=1,
        side=Side.BUY,
        order_type=OrderType.LIMIT,
        price=100.50,
        quantity=25,
        timestamp=1,
    )

    assert order.remaining_quantity == order.quantity


def test_market_order_without_price_is_valid() -> None:
    order = Order(
        order_id=2,
        side=Side.SELL,
        order_type=OrderType.MARKET,
        price=None,
        quantity=10,
        timestamp=2,
    )

    assert order.price is None
    assert order.remaining_quantity == 10


@pytest.mark.parametrize(
    ("overrides", "message"),
    [
        ({"order_id": 0}, "order_id must be positive"),
        ({"order_id": -1}, "order_id must be positive"),
        ({"quantity": 0}, "quantity must be positive"),
        ({"quantity": -1}, "quantity must be positive"),
        ({"timestamp": -1}, "timestamp cannot be negative"),
    ],
)
def test_order_rejects_invalid_numeric_fields(
    overrides: dict[str, int | float], message: str
) -> None:
    values = {
        "order_id": 1,
        "side": Side.BUY,
        "order_type": OrderType.LIMIT,
        "price": 100.50,
        "quantity": 25,
        "timestamp": 1,
    }
    values.update(overrides)

    with pytest.raises(ValueError, match=message):
        Order(**values)


def test_market_order_rejects_price() -> None:
    with pytest.raises(ValueError, match="market orders must not specify a price"):
        Order(
            order_id=1,
            side=Side.BUY,
            order_type=OrderType.MARKET,
            price=100.50,
            quantity=25,
            timestamp=1,
        )


@pytest.mark.parametrize("price", [None, 0, -10])
def test_limit_order_requires_positive_price(price: float | None) -> None:
    with pytest.raises(ValueError, match="limit order price must be positive"):
        Order(
            order_id=1,
            side=Side.BUY,
            order_type=OrderType.LIMIT,
            price=price,
            quantity=25,
            timestamp=1,
        )
