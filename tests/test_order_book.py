import pytest

from mercury.book.order import Order, OrderType, Side
from mercury.book.order_book import LimitOrderBook


def make_limit_order(
    order_id: int,
    side: Side,
    price: float,
    quantity: int = 10,
    timestamp: int = 1,
) -> Order:
    return Order(
        order_id=order_id,
        side=side,
        order_type=OrderType.LIMIT,
        price=price,
        quantity=quantity,
        timestamp=timestamp,
    )


def test_add_buy_order_to_bids() -> None:
    book = LimitOrderBook()
    order = make_limit_order(1, Side.BUY, 100.0)

    book.add_order(order)

    assert 100.0 in book.bids
    assert book.bids[100.0][0] == order


def test_add_sell_order_to_asks() -> None:
    book = LimitOrderBook()
    order = make_limit_order(1, Side.SELL, 101.0)

    book.add_order(order)

    assert 101.0 in book.asks
    assert book.asks[101.0][0] == order


def test_same_price_preserves_fifo_order() -> None:
    book = LimitOrderBook()

    first = make_limit_order(1, Side.BUY, 100.0, timestamp=1)
    second = make_limit_order(2, Side.BUY, 100.0, timestamp=2)

    book.add_order(first)
    book.add_order(second)

    assert list(book.bids[100.0]) == [first, second]


def test_best_bid_returns_highest_bid() -> None:
    book = LimitOrderBook()

    book.add_order(make_limit_order(1, Side.BUY, 99.0))
    book.add_order(make_limit_order(2, Side.BUY, 101.0))
    book.add_order(make_limit_order(3, Side.BUY, 100.0))

    assert book.best_bid() == 101.0


def test_best_ask_returns_lowest_ask() -> None:
    book = LimitOrderBook()

    book.add_order(make_limit_order(1, Side.SELL, 103.0))
    book.add_order(make_limit_order(2, Side.SELL, 101.0))
    book.add_order(make_limit_order(3, Side.SELL, 102.0))

    assert book.best_ask() == 101.0


def test_empty_book_has_no_best_prices() -> None:
    book = LimitOrderBook()

    assert book.best_bid() is None
    assert book.best_ask() is None


def test_market_order_cannot_rest_in_book() -> None:
    book = LimitOrderBook()

    order = Order(
        order_id=1,
        side=Side.BUY,
        order_type=OrderType.MARKET,
        price=None,
        quantity=10,
        timestamp=1,
    )

    with pytest.raises(
        ValueError,
        match="only limit orders can rest in the order book",
    ):
        book.add_order(order)


def test_remove_filled_front_removes_order_and_empty_price_level() -> None:
    book = LimitOrderBook()
    order = make_limit_order(
        order_id=1,
        side=Side.BUY,
        price=100.0,
        quantity=10,
    )

    book.add_order(order)
    order.remaining_quantity = 0

    book.remove_filled_front(Side.BUY, 100.0)

    assert 100.0 not in book.bids


def test_remove_filled_front_keeps_unfilled_orders() -> None:
    book = LimitOrderBook()

    first = make_limit_order(1, Side.BUY, 100.0, timestamp=1)
    second = make_limit_order(2, Side.BUY, 100.0, timestamp=2)

    book.add_order(first)
    book.add_order(second)

    first.remaining_quantity = 0

    book.remove_filled_front(Side.BUY, 100.0)

    assert list(book.bids[100.0]) == [second]


def test_cancel_order_removes_correct_order() -> None:
    book = LimitOrderBook()

    first = make_limit_order(1, Side.BUY, 100.0, timestamp=1)
    second = make_limit_order(2, Side.BUY, 100.0, timestamp=2)

    book.add_order(first)
    book.add_order(second)

    cancelled = book.cancel_order(2, Side.BUY)

    assert cancelled is True
    assert list(book.bids[100.0]) == [first]


def test_cancel_order_removes_empty_price_level() -> None:
    book = LimitOrderBook()

    order = make_limit_order(1, Side.SELL, 101.0)

    book.add_order(order)

    cancelled = book.cancel_order(1, Side.SELL)

    assert cancelled is True
    assert 101.0 not in book.asks


def test_cancel_missing_order_returns_false() -> None:
    book = LimitOrderBook()

    cancelled = book.cancel_order(999, Side.BUY)

    assert cancelled is False

def test_cancel_partially_filled_order() -> None:
    book = LimitOrderBook()

    order = make_limit_order(
        1,
        Side.BUY,
        100.0,
        quantity=50,
        timestamp=1,
    )

    book.add_order(order)

    order.remaining_quantity = 20

    cancelled = book.cancel_order(
        order.order_id,
        Side.BUY,
    )

    assert cancelled is True
    assert 100.0 not in book.bids