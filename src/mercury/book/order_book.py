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
