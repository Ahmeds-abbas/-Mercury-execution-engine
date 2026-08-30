from mercury.book.order import Order, OrderType, Side
from mercury.book.order_book import LimitOrderBook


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