from mercury.book.matching import submit_order
from mercury.book.order import OrderType, Side
from mercury.book.order_book import LimitOrderBook
from mercury.book.order_factory import OrderFactory
from mercury.book.order_id import OrderIdGenerator


def test_first_generated_order_id_is_one() -> None:
    generator = OrderIdGenerator()

    assert generator.next_id() == 1


def test_generated_order_ids_increase_monotonically() -> None:
    generator = OrderIdGenerator()

    assert [generator.next_id() for _ in range(4)] == [1, 2, 3, 4]


def test_factory_assigns_different_ids_to_separate_orders() -> None:
    factory = OrderFactory()

    first = factory.create_order(
        side=Side.BUY,
        order_type=OrderType.LIMIT,
        price=100.0,
        quantity=10,
        timestamp=1,
    )
    second = factory.create_order(
        side=Side.BUY,
        order_type=OrderType.LIMIT,
        price=100.0,
        quantity=10,
        timestamp=2,
    )

    assert first.order_id == 1
    assert second.order_id == 2


def test_factory_ids_are_unique_across_sides_and_order_types() -> None:
    factory = OrderFactory()

    orders = [
        factory.create_order(
            side=Side.BUY,
            order_type=OrderType.LIMIT,
            price=100.0,
            quantity=10,
            timestamp=1,
        ),
        factory.create_order(
            side=Side.SELL,
            order_type=OrderType.LIMIT,
            price=101.0,
            quantity=10,
            timestamp=2,
        ),
        factory.create_order(
            side=Side.BUY,
            order_type=OrderType.MARKET,
            price=None,
            quantity=10,
            timestamp=3,
        ),
        factory.create_order(
            side=Side.SELL,
            order_type=OrderType.MARKET,
            price=None,
            quantity=10,
            timestamp=4,
        ),
    ]

    assert [order.order_id for order in orders] == [1, 2, 3, 4]


def test_filled_order_ids_remain_stable_and_are_not_reused() -> None:
    factory = OrderFactory()
    book = LimitOrderBook()
    resting_sell = factory.create_order(
        side=Side.SELL,
        order_type=OrderType.LIMIT,
        price=100.0,
        quantity=10,
        timestamp=1,
    )
    incoming_buy = factory.create_order(
        side=Side.BUY,
        order_type=OrderType.MARKET,
        price=None,
        quantity=10,
        timestamp=2,
    )

    submit_order(resting_sell, book)
    trades = submit_order(incoming_buy, book)
    next_order = factory.create_order(
        side=Side.SELL,
        order_type=OrderType.MARKET,
        price=None,
        quantity=5,
        timestamp=3,
    )

    assert resting_sell.order_id == 1
    assert incoming_buy.order_id == 2
    assert trades[0].buyer_order_id == 2
    assert trades[0].seller_order_id == 1
    assert next_order.order_id == 3


def test_cancelled_order_id_remains_stable_and_is_not_reused() -> None:
    factory = OrderFactory()
    book = LimitOrderBook()
    cancelled_order = factory.create_order(
        side=Side.BUY,
        order_type=OrderType.LIMIT,
        price=100.0,
        quantity=10,
        timestamp=1,
    )

    submit_order(cancelled_order, book)
    assert book.cancel_order(cancelled_order.order_id, Side.BUY) is True

    next_order = factory.create_order(
        side=Side.SELL,
        order_type=OrderType.LIMIT,
        price=101.0,
        quantity=10,
        timestamp=2,
    )

    assert cancelled_order.order_id == 1
    assert next_order.order_id == 2
