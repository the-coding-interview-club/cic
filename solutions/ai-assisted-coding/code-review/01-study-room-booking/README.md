# 01 · Study Room Booking: reference review

## Verdict

**Not ready to merge.** The tests pass, but they only cover the easy cases. The code breaks three requirements.

## Issues

### 1. Back-to-back bookings are rejected (requirement 3)

The overlap check uses `<=`, so a booking ending at 660 conflicts with one starting at 660.

- Existing: `{"room": "A", "start": 600, "end": 660}`
- Request: `{"room": "A", "start": 660, "end": 720}` → returns `False`, should be `True`

Fix: use strict comparisons: `booking["start"] < request["end"] and request["start"] < booking["end"]`.

### 2. Rooms are ignored (requirement 2)

Every existing booking is checked, even in other rooms.

- Existing: `{"room": "A", "start": 600, "end": 660}`
- Request: `{"room": "B", "start": 600, "end": 660}` → returns `False`, should be `True`

Fix: skip bookings where `booking["room"] != request["room"]`.

### 3. Zero or negative lengths are allowed (requirement 4)

Only the maximum is checked.

- Request: `{"room": "A", "start": 660, "end": 600}` → returns `True`, should be `False`

Fix: reject when `request["end"] - request["start"] <= 0`.

## Missing tests

- Back-to-back bookings (both before and after an existing booking)
- Same time, different rooms
- Zero-length and end-before-start requests
- Exactly 120 minutes (allowed) vs. 121 (rejected)

## Fixed version

```python
MAX_MINUTES = 120


def can_book(existing, request):
    """Return True if `request` can be added to the `existing` bookings."""
    length = request["end"] - request["start"]
    if length <= 0 or length > MAX_MINUTES:
        return False

    for booking in existing:
        if booking["room"] != request["room"]:
            continue
        if booking["start"] < request["end"] and request["start"] < booking["end"]:
            return False

    return True
```

## What reviewers usually miss

"All tests pass" only means the tests that exist pass. A good review checks each requirement against the code, not just the test results.
