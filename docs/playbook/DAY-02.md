# Day 2 – Building the Order Book

## Objective

Implement the core matching engine using price-time priority.

---

# What Was Built

## OrderBook

Implemented:

- add_order()
- _match()
- cancel_order()

Properties:

- best_bid
- best_ask
- spread_bps

---

# Business Rules

- BUY orders search the SELL book.
- SELL orders search the BUY book.
- Best price has priority.
- At the same price, oldest order executes first.
- Trade quantity is the minimum of buyer and seller remaining quantities.
- Trades execute at the resting order's price.
- Fully filled resting orders are removed from the book.
- Empty price levels are removed.

---

# Tests

Implemented:

- No crossing prices
- Exact match
- Partial fill
- Price priority
- Time priority
- Order cancellation

All tests passing.

---

# Engineering Decisions

## Why separate bids and asks?

Allows independent optimization and matching.

## Why Dict[Price, List[Order]]?

Dictionary organizes by price.
List preserves FIFO order.

## Why separate orders dictionary?

O(1) lookup by order ID for cancellation.

---

# Lessons Learned

- Business rules should drive the algorithm.
- Data structures are chosen based on required operations.
- Price priority always comes before time priority.
- One incoming order can generate multiple trades.
- Code becomes much simpler after understanding the business process.

---

# Future Improvements

- Replace list with deque for O(1) front removal.
- Replace repeated sorting with a more efficient ordered structure.
- Refactor repeated book operations into helper methods.

---

# Reflection

Today I stopped thinking about Python syntax and started thinking about how an exchange works.