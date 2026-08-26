from dataclasses import dataclass, field
from enum import Enum
class Side(Enum):
    BUY = "BUY"
    SELL = "SELL"

class OrderType(Enum):
    MARKET = "MARKET"
    LIMIT = "LIMIT"

@dataclass
class Order:
    order_id: int
    side: Side
    order_type: OrderType
    price: float | None
    quantity: int
    timestamp: float
    remaining_quantity: int = field(init=False)

    def __post_init__(self) -> None:
        if self.order_id < 0:
            raise ValueError("Order ID must be non-negative.")
        if self.quantity <= 0:
            raise ValueError("Quantity must be positive.")
        if not 0 <= self.remaining_quantity <= self.quantity:
            raise ValueError("remaining_quantity must be between 0 and quantity")
        if self.order_type == OrderType.MARKET and self.price is not None:
            raise ValueError("Market orders should not have a price.")
        if self.order_type == OrderType.LIMIT and self.price is None:
            raise ValueError("Limit orders must have a price.")
        if self.timestamp < 0:
            raise ValueError("timestamp cannot be negative")
        self.remaining_quantity = self.quantity