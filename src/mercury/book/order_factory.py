from mercury.book.order import Order, OrderType, Side
from mercury.book.order_id import OrderIdGenerator


class OrderFactory:
    """Create orders using IDs owned by this exchange-facing factory."""

    def __init__(self, id_generator: OrderIdGenerator | None = None) -> None:
        self._id_generator = id_generator or OrderIdGenerator()

    def create_order(
        self,
        *,
        side: Side,
        order_type: OrderType,
        price: float | None,
        quantity: int,
        timestamp: int,
    ) -> Order:
        return Order(
            order_id=self._id_generator.next_id(),
            side=side,
            order_type=order_type,
            price=price,
            quantity=quantity,
            timestamp=timestamp,
        )
