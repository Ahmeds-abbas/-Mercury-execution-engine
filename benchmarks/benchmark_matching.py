"""Measure FIFO matching throughput for a single populated price level."""

import argparse
import statistics
from collections.abc import Callable
from time import perf_counter

from mercury.book.matching import match_order, submit_order
from mercury.book.order import OrderType, Side
from mercury.book.order_book import LimitOrderBook
from mercury.book.order_factory import OrderFactory


def positive_int(value: str) -> int:
    parsed = int(value)
    if parsed <= 0:
        raise argparse.ArgumentTypeError("value must be positive")
    return parsed


def validate_complete_match(
    order_count: int,
    trade_count: int,
    remaining_quantity: int,
    book: LimitOrderBook,
) -> None:
    if trade_count != order_count:
        raise RuntimeError(f"expected {order_count} trades, received {trade_count}")
    if remaining_quantity != 0:
        raise RuntimeError("incoming order was not fully filled")
    if book.asks:
        raise RuntimeError("filled ask price levels were not removed")


def benchmark_single_level_matching(order_count: int) -> float:
    book = LimitOrderBook()
    factory = OrderFactory()

    for timestamp in range(order_count):
        book.add_order(
            factory.create_order(
                side=Side.SELL,
                order_type=OrderType.LIMIT,
                price=100.0,
                quantity=1,
                timestamp=timestamp,
            )
        )

    incoming = factory.create_order(
        side=Side.BUY,
        order_type=OrderType.MARKET,
        price=None,
        quantity=order_count,
        timestamp=order_count,
    )

    started_at = perf_counter()
    trades = match_order(incoming, book)
    elapsed = perf_counter() - started_at

    validate_complete_match(
        order_count,
        len(trades),
        incoming.remaining_quantity,
        book,
    )

    return elapsed


def benchmark_multi_level_matching(order_count: int, level_count: int) -> float:
    book = LimitOrderBook()
    factory = OrderFactory()
    levels_used = min(order_count, level_count)

    for timestamp in range(order_count):
        book.add_order(
            factory.create_order(
                side=Side.SELL,
                order_type=OrderType.LIMIT,
                price=100.0 + (timestamp % levels_used),
                quantity=1,
                timestamp=timestamp,
            )
        )

    incoming = factory.create_order(
        side=Side.BUY,
        order_type=OrderType.MARKET,
        price=None,
        quantity=order_count,
        timestamp=order_count,
    )

    started_at = perf_counter()
    trades = match_order(incoming, book)
    elapsed = perf_counter() - started_at

    validate_complete_match(
        order_count,
        len(trades),
        incoming.remaining_quantity,
        book,
    )

    return elapsed


def benchmark_end_to_end_submit_and_match(order_count: int) -> float:
    book = LimitOrderBook()
    factory = OrderFactory()
    trade_count = 0

    started_at = perf_counter()
    for index in range(order_count):
        resting_sell = factory.create_order(
            side=Side.SELL,
            order_type=OrderType.LIMIT,
            price=100.0,
            quantity=1,
            timestamp=index * 2,
        )
        submit_order(resting_sell, book)

        incoming_buy = factory.create_order(
            side=Side.BUY,
            order_type=OrderType.MARKET,
            price=None,
            quantity=1,
            timestamp=index * 2 + 1,
        )
        trade_count += len(submit_order(incoming_buy, book))
    elapsed = perf_counter() - started_at

    validate_complete_match(order_count, trade_count, 0, book)

    return elapsed


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--orders",
        type=positive_int,
        default=10_000,
        help="number of one-unit resting orders per run (default: 10000)",
    )
    parser.add_argument(
        "--levels",
        type=positive_int,
        default=100,
        help="price levels used by the multi-level scenario (default: 100)",
    )
    parser.add_argument(
        "--repeats",
        type=positive_int,
        default=5,
        help="number of measured runs (default: 5)",
    )
    return parser.parse_args()


def report_benchmark(
    label: str,
    order_count: int,
    repeats: int,
    benchmark: Callable[[], float],
) -> None:
    durations = [benchmark() for _ in range(repeats)]
    throughputs = [order_count / duration for duration in durations]

    print(label)
    for run_number, (duration, throughput) in enumerate(
        zip(durations, throughputs, strict=True),
        start=1,
    ):
        print(f"run {run_number}: {duration:.6f}s ({throughput:,.0f} matches/s)")

    print(f"median: {statistics.median(throughputs):,.0f} matches/s")


def main() -> None:
    args = parse_args()
    print(f"Workload: {args.orders:,} matches per run; {args.repeats} measured runs")

    report_benchmark(
        "\n1. Single-price-level matching",
        args.orders,
        args.repeats,
        lambda: benchmark_single_level_matching(args.orders),
    )
    report_benchmark(
        f"\n2. Multi-price-level matching ({min(args.orders, args.levels):,} levels)",
        args.orders,
        args.repeats,
        lambda: benchmark_multi_level_matching(args.orders, args.levels),
    )
    report_benchmark(
        "\n3. End-to-end create + submit + match",
        args.orders,
        args.repeats,
        lambda: benchmark_end_to_end_submit_and_match(args.orders),
    )


if __name__ == "__main__":
    main()
