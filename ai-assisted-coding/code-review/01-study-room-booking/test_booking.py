from booking import can_book


def test_allows_booking_in_empty_room():
    assert can_book([], {"room": "A", "start": 600, "end": 660})


def test_rejects_overlapping_booking():
    existing = [{"room": "A", "start": 600, "end": 660}]
    assert not can_book(existing, {"room": "A", "start": 630, "end": 690})


def test_rejects_booking_longer_than_two_hours():
    assert not can_book([], {"room": "A", "start": 600, "end": 780})
