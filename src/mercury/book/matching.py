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


def match_quantity(incoming: Order, resting: Order) -> int:
    trade_quantity = min(
        incoming.remaining_quantity,
        resting.remaining_quantity,
    )

    incoming.remaining_quantity -= trade_quantity
    resting.remaining_quantity -= trade_quantity

    return trade_quantity


def match_order(order: Order, book: LimitOrderBook) -> int:
    total_traded = 0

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

        traded = match_quantity(order, resting_order)
        total_traded += traded

        book.remove_filled_front(
            resting_order.side,
            best_price,
        )

    return total_traded
