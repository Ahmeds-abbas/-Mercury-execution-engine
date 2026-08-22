# Lesson 1 — The Limit Order Book

## What it is

A limit order book is the exchange's organized collection of outstanding buy and sell limit orders.

- A **bid** is an order to buy.
- An **ask** is an order to sell.
- The **best bid** is the highest current buy price.
- The **best ask** is the lowest current sell price.
- The difference is the **spread**.

## Limit order

A limit order specifies a maximum buy price or minimum sell price.

Example:

BUY 100 shares @ 99.50

The buyer will pay at most 99.50.

## Market order

A market order requests immediate execution against the best available opposite-side liquidity.

## Price-time priority

Mercury's first exchange model uses:

1. Better price first.
2. For equal prices, older order first.

Example bid book:

| Price | Time | Quantity |
|---:|---:|---:|
| 100.10 | 09:00:01 | 50 |
| 100.10 | 09:00:03 | 30 |
| 100.00 | 09:00:00 | 100 |

A sell order that can trade at 100.10 must hit the 50-share order before the later 30-share order.

## Partial fill

If a 70-share sell order hits the two 100.10 bids above:

- first bid: 50 shares completely filled
- second bid: 20 shares filled
- second bid: 10 shares remain

## Invariants we will enforce

- Remaining quantity is never negative.
- Filled quantity cannot exceed original quantity.
- Price priority is never violated.
- Time priority is never violated within a price level.
- Every trade has exactly one buyer and one seller.
- Book state after matching is deterministic for the same event sequence.

## Check yourself

1. Why is the highest bid better than a lower bid?
2. If two bids have the same price, which one executes first?
3. A sell market order for 80 arrives when the best bid has only 50 shares. What happens to the remaining 30?
4. Why should the matching engine be separated from TWAP/VWAP logic?
