It is AUG 1st 2026,

today is day 1,

just trying to build a distributed matching system, 

now to buold this, we need to know a few things like what is an orderbook, what do orders get matched etc

order book is nothing but a white board where all the buy sell orders are displayed with their volumes 

now a matching engine matches these, but how?. It uses 2 methods PRO RATA or FIFO
PRO Rata is a proportional methods, FIFO is a straight forward 1st in 1st out 


# Day 1 – Domain Modeling

## Objective

Build the foundation of the matching engine by designing the core business entities.

---

# What Was Built

## Order

Represents a user's intent to buy or sell.

Fields:

- order_id
- side
- price
- quantity
- remaining_quantity
- status
- created_at

Business Methods:

- fill()
- cancel()

---

## Trade

Represents an executed transaction between two orders.

Fields:

- trade_id
- buy_order_id
- sell_order_id
- price
- quantity
- executed_at

---

# Business Rules

- Original quantity never changes.
- Remaining quantity tracks execution.
- Orders transition through valid states.
- Filled orders cannot be cancelled.
- Cancelled orders cannot be filled.
- Invalid fills raise exceptions.

---

# Testing

Implemented pytest test suite covering:

- Order creation
- Partial fill
- Complete fill
- Invalid quantities
- Cancelled order protection
- Cancellation workflow

---

# Engineering Decisions

## Why Decimal?

Avoid floating point precision errors.

---

## Why UUID?

Globally unique identifiers suitable for distributed systems.

---

## Why Enums?

Prevent invalid string values and improve type safety.

---

## Why __post_init__()?

Automatically initialize derived fields after object creation.

---

## Why quantity and remaining_quantity?

Preserve original order history while tracking execution.

---

## Lessons Learned

- Model the business before writing code.
- Validate before mutating state.
- Tests protect business rules.
- State transitions are easier to reason about than scattered conditions.
- Good object design reduces bugs later.

---

# Bugs Found

## Bug

Cancelled orders could still be filled.

### Cause

fill() did not check for terminal states.

### Fix

Added validation preventing fills on cancelled orders.

Added regression test.

---

# Git

Initial project commit completed.
