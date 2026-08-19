# Refund policy spec

## What it does
Turns one order into a refund. Amounts are whole-won integers.

## Boundaries
- From the order day through day 7, the full amount. Day 7 is included.
- From day 8 through day 30, half. Day 30 is included.
- From day 31 on, zero.
- If the refund is zero, the shipping fee is not returned either.

## What it does not do
- This function knows nothing about membership grade. The caller handles it.
- This function knows nothing about shipping status. The caller blocks it.

## Failure
- An order date later than today raises ValueError.
- A negative amount raises ValueError.

## Checks
- Build tests from four values: day 7 and day 8, day 30 and day 31.
