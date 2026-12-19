MAX_MINUTES = 120


def can_book(existing, request):
    """Return True if `request` can be added to the `existing` bookings."""
    if request["end"] - request["start"] > MAX_MINUTES:
        return False

    for booking in existing:
        if booking["start"] <= request["end"] and request["start"] <= booking["end"]:
            return False

    return True
