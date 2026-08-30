import pytest

from mercury.book.matching import can_cross
from mercury.book.order import Order, OrderType, Side
from mercury.book.order_book import LimitOrderBook


def make_order(
    order_id: int,
    side: Side,
    order_type: OrderType,
    price: float | None,
) -> Order:
    return Order(
        order_id=order_id,
        side=side,
        order_type=order_type,
        price=price,
        quantity=10,
        timestamp=1,
    )


@pytest.mark.parametrize("side", [Side.BUY, Side.SELL])
@pytest.mark.parametrize("order_type", [OrderType.LIMIT, OrderType.MARKET])
def test_order_cannot_cross_empty_book(side: Side, order_type: OrderType) -> None:
    book = LimitOrderBook()
    price = 100.0 if order_type == OrderType.LIMIT else None
    order = make_order(1, side, order_type, price)

    assert can_cross(order, book) is False


@pytest.mark.parametrize(
    ("price", "expected"),
    [
        (99.0, False),
        (100.0, True),
        (101.0, True),
    ],
)
def test_buy_limit_order_crosses_at_or_above_best_ask(
    price: float, expected: bool
) -> None:
    book = LimitOrderBook()
    book.add_order(make_order(1, Side.SELL, OrderType.LIMIT, 100.0))
    incoming = make_order(2, Side.BUY, OrderType.LIMIT, price)

    assert can_cross(incoming, book) is expected


@pytest.mark.parametrize(
    ("price", "expected"),
    [
        (99.0, True),
        (100.0, True),
        (101.0, False),
    ],
)
def test_sell_limit_order_crosses_at_or_below_best_bid(
    price: float, expected: bool
) -> None:
    book = LimitOrderBook()
    book.add_order(make_order(1, Side.BUY, OrderType.LIMIT, 100.0))
    incoming = make_order(2, Side.SELL, OrderType.LIMIT, price)

    assert can_cross(incoming, book) is expected


@pytest.mark.parametrize(
    ("incoming_side", "resting_side"),
    [
        (Side.BUY, Side.SELL),
        (Side.SELL, Side.BUY),
    ],
)
def test_market_order_crosses_available_opposite_liquidity(
    incoming_side: Side, resting_side: Side
) -> None:
    book = LimitOrderBook()
    book.add_order(make_order(1, resting_side, OrderType.LIMIT, 100.0))
    incoming = make_order(2, incoming_side, OrderType.MARKET, None)

    assert can_cross(incoming, book) is True
