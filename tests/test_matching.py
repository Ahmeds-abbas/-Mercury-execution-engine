import pytest

from mercury.book.matching import can_cross, match_order, match_quantity
from mercury.book.order import Order, OrderType, Side
from mercury.book.order_book import LimitOrderBook


def make_order(
    order_id: int,
    side: Side,
    order_type: OrderType,
    quantity: int,
    price: float | None,
    timestamp: int,
) -> Order:
    return Order(
        order_id=order_id,
        side=side,
        order_type=order_type,
        price=price,
        quantity=quantity,
        timestamp=timestamp,
    )


@pytest.mark.parametrize("side", [Side.BUY, Side.SELL])
@pytest.mark.parametrize("order_type", [OrderType.LIMIT, OrderType.MARKET])
def test_order_cannot_cross_empty_book(side: Side, order_type: OrderType) -> None:
    book = LimitOrderBook()
    price = 100.0 if order_type == OrderType.LIMIT else None
    order = make_order(1, side, order_type, 10, price, 1)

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
    book.add_order(make_order(1, Side.SELL, OrderType.LIMIT, 10, 100.0, 1))
    incoming = make_order(2, Side.BUY, OrderType.LIMIT, 10, price, 2)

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
    book.add_order(make_order(1, Side.BUY, OrderType.LIMIT, 10, 100.0, 1))
    incoming = make_order(2, Side.SELL, OrderType.LIMIT, 10, price, 2)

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
    book.add_order(make_order(1, resting_side, OrderType.LIMIT, 10, 100.0, 1))
    incoming = make_order(2, incoming_side, OrderType.MARKET, 10, None, 2)

    assert can_cross(incoming, book) is True


def test_match_quantity_fully_fills_resting_order() -> None:
    incoming = make_order(
        1,
        Side.BUY,
        OrderType.MARKET,
        80,
        None,
        1,
    )

    resting = make_order(
        2,
        Side.SELL,
        OrderType.LIMIT,
        30,
        101.0,
        2,
    )

    traded = match_quantity(incoming, resting)

    assert traded == 30
    assert incoming.remaining_quantity == 50
    assert resting.remaining_quantity == 0


def test_match_quantity_fully_fills_incoming_order() -> None:
    incoming = make_order(
        1,
        Side.BUY,
        OrderType.MARKET,
        20,
        None,
        1,
    )

    resting = make_order(
        2,
        Side.SELL,
        OrderType.LIMIT,
        100,
        101.0,
        2,
    )

    traded = match_quantity(incoming, resting)

    assert traded == 20
    assert incoming.remaining_quantity == 0
    assert resting.remaining_quantity == 80

def test_market_buy_matches_across_multiple_price_levels() -> None:
    book = LimitOrderBook()

    first_sell = make_order(
        1,
        Side.SELL,
        OrderType.LIMIT,
        30,
        101.0,
        1,
    )

    second_sell = make_order(
        2,
        Side.SELL,
        OrderType.LIMIT,
        100,
        102.0,
        2,
    )

    book.add_order(first_sell)
    book.add_order(second_sell)

    incoming = make_order(
        3,
        Side.BUY,
        OrderType.MARKET,
        80,
        None,
        3,
    )

    trades = match_order(incoming, book)

    assert sum(trade.quantity for trade in trades) == 80
    assert incoming.remaining_quantity == 0

    assert 101.0 not in book.asks
    assert book.asks[102.0][0].remaining_quantity == 50


def test_market_sell_matches_across_multiple_price_levels() -> None:
    book = LimitOrderBook()

    first_buy = make_order(
        1,
        Side.BUY,
        OrderType.LIMIT,
        30,
        100.0,
        1,
    )

    second_buy = make_order(
        2,
        Side.BUY,
        OrderType.LIMIT,
        100,
        99.0,
        2,
    )

    book.add_order(first_buy)
    book.add_order(second_buy)

    incoming = make_order(
        3,
        Side.SELL,
        OrderType.MARKET,
        80,
        None,
        3,
    )

    trades = match_order(incoming, book)

    assert sum(trade.quantity for trade in trades) == 80
    assert incoming.remaining_quantity == 0

    assert 100.0 not in book.bids
    assert book.bids[99.0][0].remaining_quantity == 50


def test_limit_buy_stops_when_next_ask_is_above_limit() -> None:
    book = LimitOrderBook()

    book.add_order(
        make_order(
            1,
            Side.SELL,
            OrderType.LIMIT,
            30,
            101.0,
            1,
        )
    )

    book.add_order(
        make_order(
            2,
            Side.SELL,
            OrderType.LIMIT,
            100,
            102.0,
            2,
        )
    )

    incoming = make_order(
        3,
        Side.BUY,
        OrderType.LIMIT,
        80,
        101.0,
        3,
    )

    trades = match_order(incoming, book)

    assert sum(trade.quantity for trade in trades) == 30
    assert incoming.remaining_quantity == 50

    assert 101.0 not in book.asks
    assert book.asks[102.0][0].remaining_quantity == 100


def test_matching_creates_trade_records() -> None:
    book = LimitOrderBook()

    resting_sell = make_order(
        1,
        Side.SELL,
        OrderType.LIMIT,
        30,
        101.0,
        1,
    )

    book.add_order(resting_sell)

    incoming_buy = make_order(
        2,
        Side.BUY,
        OrderType.MARKET,
        20,
        None,
        2,
    )

    trades = match_order(incoming_buy, book)

    assert len(trades) == 1

    trade = trades[0]

    assert trade.buyer_order_id == 2
    assert trade.seller_order_id == 1
    assert trade.price == 101.0
    assert trade.quantity == 20
    assert trade.timestamp == 2

def test_same_price_orders_match_fifo() -> None:
    book = LimitOrderBook()

    first = make_order(
        1,
        Side.SELL,
        OrderType.LIMIT,
        30,
        101.0,
        1,
    )

    second = make_order(
        2,
        Side.SELL,
        OrderType.LIMIT,
        30,
        101.0,
        2,
    )

    book.add_order(first)
    book.add_order(second)

    incoming = make_order(
        3,
        Side.BUY,
        OrderType.MARKET,
        40,
        None,
        3,
    )

    trades = match_order(incoming, book)

    assert len(trades) == 2

    assert trades[0].seller_order_id == 1
    assert trades[0].quantity == 30

    assert trades[1].seller_order_id == 2
    assert trades[1].quantity == 10

    assert second.remaining_quantity == 20

def test_market_order_can_exhaust_all_opposite_liquidity() -> None:
    book = LimitOrderBook()

    book.add_order(
        make_order(
            1,
            Side.SELL,
            OrderType.LIMIT,
            20,
            101.0,
            1,
        )
    )

    incoming = make_order(
        2,
        Side.BUY,
        OrderType.MARKET,
        50,
        None,
        2,
    )

    trades = match_order(incoming, book)

    assert sum(trade.quantity for trade in trades) == 20
    assert incoming.remaining_quantity == 30
    assert book.best_ask() is None

def test_exact_fill_leaves_both_orders_at_zero() -> None:
    book = LimitOrderBook()

    resting = make_order(
        1,
        Side.SELL,
        OrderType.LIMIT,
        25,
        101.0,
        1,
    )

    book.add_order(resting)

    incoming = make_order(
        2,
        Side.BUY,
        OrderType.MARKET,
        25,
        None,
        2,
    )

    trades = match_order(incoming, book)

    assert len(trades) == 1
    assert trades[0].quantity == 25

    assert incoming.remaining_quantity == 0
    assert resting.remaining_quantity == 0
    assert book.best_ask() is None    

def test_already_filled_incoming_order_does_nothing() -> None:
    book = LimitOrderBook()

    resting = make_order(
        1,
        Side.SELL,
        OrderType.LIMIT,
        20,
        101.0,
        1,
    )
    book.add_order(resting)

    incoming = make_order(
        2,
        Side.BUY,
        OrderType.MARKET,
        10,
        None,
        2,
    )

    incoming.remaining_quantity = 0

    trades = match_order(incoming, book)

    assert trades == []
    assert resting.remaining_quantity == 20


def test_matching_never_produces_negative_remaining_quantity() -> None:
    incoming = make_order(
        1,
        Side.BUY,
        OrderType.MARKET,
        100,
        None,
        1,
    )

    resting = make_order(
        2,
        Side.SELL,
        OrderType.LIMIT,
        30,
        101.0,
        2,
    )

    traded = match_quantity(incoming, resting)

    assert traded == 30
    assert incoming.remaining_quantity == 70
    assert resting.remaining_quantity == 0

    assert incoming.remaining_quantity >= 0
    assert resting.remaining_quantity >= 0    