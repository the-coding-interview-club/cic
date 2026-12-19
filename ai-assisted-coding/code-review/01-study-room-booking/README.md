# 01 · Study Room Booking

**Difficulty:** Easy · **Time:** 20 min · **Language:** Python

## Scenario

The library lets students book study rooms. A teammate opened a PR that adds `can_book()`, which decides if a new booking request can be added. They say it's ready to merge because all the tests pass.

## Requirements

1. A booking has a `room`, a `start`, and an `end` (minutes since midnight).
2. Two bookings **in the same room** can't overlap.
3. Back-to-back bookings are allowed: one can end at 11:00 and the next can start at 11:00.
4. A booking must last more than 0 minutes and at most 120 minutes.

## Files

- [`booking.py`](booking.py): the proposed change
- [`test_booking.py`](test_booking.py): the tests included in the PR

Run the tests: `python -m pytest`

## Your task

Write a review comment as if you were the reviewer:
- Is it ready to merge?
- Which requirements does it break? Give an example input for each.
- What tests are missing?

## AI policy

AI can explain the code or concepts. You find the problems and write the review.

## Reference answer

[`solutions/ai-assisted-coding/code-review/01-study-room-booking/`](../../../solutions/ai-assisted-coding/code-review/01-study-room-booking/) (try first!)
