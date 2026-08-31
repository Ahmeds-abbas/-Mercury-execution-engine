from dataclasses import dataclass


@dataclass
class Trade:
    buyer_order_id: int
    seller_order_id: int
    price: float
    quantity: int
    timestamp: int
