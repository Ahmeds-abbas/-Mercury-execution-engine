from collections import deque

from mercury.book.order import Order, Side
from src.mercury import book
from src.mercury.book import order


class LimitOrderBook:
    def __init__(self) -> None:
        self.bids: dict[float, deque[Order]] = {}
        self.asks: dict[float, deque[Order]] = {}

    def add_order(self, order: Order) -> None:
        if order.price is None:
            raise ValueError("only limit orders can rest in the order book")

        book = self.bids if order.side == Side.BUY else self.asks

        if order.price not in book:
            book[order.price] = deque()

        book[order.price].append(order)

    def best_bid(self) -> float | None:
        if not self.bids:
            return None

        return max(self.bids)


    def best_ask(self) -> float | None:
        if not self.asks:
            return None

        return min(self.asks)

    def remove_filled_front(self, side: Side, price: float) -> None:
        book = self.bids if side == Side.BUY else self.asks

        if price not in book:
            return

        queue = book[price]

        while queue and queue[0].remaining_quantity == 0:
            queue.popleft()

        if not queue:
            del book[price]

    def cancel_order(self, order_id: int, side: Side) -> bool:
        book = self.bids if side == Side.BUY else self.asks

        for price, queue in list(book.items()):
            for order in queue:
                if order.order_id == order_id:
                    queue.remove(order)

                    if not queue:
                        del book[price]

                    return True

        return False
