from dataclasses import dataclass, field
from enum import Enum


class Side(Enum):
    BUY = "BUY"
    SELL = "SELL"


class OrderType(Enum):
    LIMIT = "LIMIT"
    MARKET = "MARKET"


@dataclass
class Order:
    order_id: int
    side: Side
    order_type: OrderType
    price: float | None
    quantity: int
    timestamp: int

    remaining_quantity: int = field(init=False)

    def __post_init__(self) -> None:
        if self.order_id <= 0:
            raise ValueError("order_id must be positive")

        if self.quantity <= 0:
            raise ValueError("quantity must be positive")

        if self.timestamp < 0:
            raise ValueError("timestamp cannot be negative")

        if self.order_type == OrderType.LIMIT:
            if self.price is None or self.price <= 0:
                raise ValueError("limit order price must be positive")

        if self.order_type == OrderType.MARKET:
            if self.price is not None:
                raise ValueError("market orders must not specify a price")

        self.remaining_quantity = self.quantity