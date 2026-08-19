---
document: Refund policy
status: settled
decided on: 2026-08-12
decided by: the payments team
code: reviewshop/refund_policy.py
tests: tests/test_refund_policy.py
---

# Refund policy

## What it does

Takes one order and returns the refund as a whole-won integer.

## Boundaries

| Condition | Value | Result |
|---|---|---|
| Days since the order | 7 or fewer | full amount |
| Days since the order | 8 through 30 | half, rounded down to the won |
| Days since the order | 31 or more | zero |
| Amount | negative | error |
| Order date | later than today | error |

Day 7 and day 30 are included. Half rounds down. A leftover won is dropped.

## What it does not do

- It does not look at shipping status. Shipping is deducted outside this function.
- It does not look at membership grade. Grade perks are applied outside.
- It does not use floating point. Amounts are whole-won integers.

## On failure

A negative amount or an order date later than today raises `ValueError`.
It does not return zero. A refusal and an error never share one value.

## How it is checked

- Day 7 and day 8
- Day 30 and day 31
- Amounts of 1 won and 0 won
- An order dated tomorrow
