from mercury.book.order import Order, OrderType, Side
from mercury.book.order_book import LimitOrderBook
from mercury.book.trade import Trade


def can_cross(order: Order, book: LimitOrderBook) -> bool:
    if order.side == Side.BUY:
        best_ask = book.best_ask()

        if best_ask is None:
            return False

        if order.order_type == OrderType.MARKET:
            return True

        return order.price >= best_ask

    best_bid = book.best_bid()

    if best_bid is None:
        return False

    if order.order_type == OrderType.MARKET:
        return True

    return order.price <= best_bid


def match_quantity(incoming: Order, resting: Order) -> int:
    trade_quantity = min(
        incoming.remaining_quantity,
        resting.remaining_quantity,
    )

    incoming.remaining_quantity -= trade_quantity
    resting.remaining_quantity -= trade_quantity

    return trade_quantity


def match_order(order: Order, book: LimitOrderBook) -> list[Trade]:
    trades: list[Trade] = []

    while order.remaining_quantity > 0 and can_cross(order, book):
        if order.side == Side.BUY:
            best_price = book.best_ask()

            if best_price is None:
                break

            resting_order = book.asks[best_price][0]

        else:
            best_price = book.best_bid()

            if best_price is None:
                break

            resting_order = book.bids[best_price][0]

        traded_quantity = match_quantity(order, resting_order)

        if order.side == Side.BUY:
            buyer_order_id = order.order_id
            seller_order_id = resting_order.order_id
        else:
            buyer_order_id = resting_order.order_id
            seller_order_id = order.order_id

        trade = Trade(
            buyer_order_id=buyer_order_id,
            seller_order_id=seller_order_id,
            price=best_price,
            quantity=traded_quantity,
            timestamp=order.timestamp,
        )

        trades.append(trade)

        book.remove_filled_front(
            resting_order.side,
            best_price,
        )

    return trades


def submit_order(order: Order, book: LimitOrderBook) -> list[Trade]:
    trades = match_order(order, book)

    if order.order_type == OrderType.LIMIT and order.remaining_quantity > 0:
        book.add_order(order)

    return trades
