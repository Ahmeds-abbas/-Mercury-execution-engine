class OrderIdGenerator:
    """Generate monotonically increasing exchange order IDs."""

    def __init__(self) -> None:
        self._next_id = 1

    def next_id(self) -> int:
        order_id = self._next_id
        self._next_id += 1
        return order_id
