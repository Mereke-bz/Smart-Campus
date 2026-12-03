"""Smart Campus Room Availability Checker (fictional data only)."""
from datetime import datetime, timedelta

MAX_DURATION_MIN = 120

# Fictional bookings: room -> list of (start, end)
BOOKINGS = {
    "A101": [(datetime(2030, 1, 10, 9, 0), datetime(2030, 1, 10, 10, 0))],
    "B202": [(datetime(2030, 1, 10, 13, 0), datetime(2030, 1, 10, 14, 30))],
}
BLOCKED_ROOMS = {"C303"}


def check_availability(room, start, duration_min, now=None, bookings=None, blocked=None):
    """Return (available: bool, message: str). Never modifies bookings."""
    now = now or datetime.now()
    bookings = BOOKINGS if bookings is None else bookings
    blocked = BLOCKED_ROOMS if blocked is None else blocked

    if start <= now:
        return False, "Start time must be in the future."
    if duration_min <= 0:
        return False, "Duration must be greater than 0 minutes."
    if duration_min > MAX_DURATION_MIN:
        return False, (
            f"Duration of {duration_min} minutes exceeds the maximum of "
            f"{MAX_DURATION_MIN} minutes. Please choose {MAX_DURATION_MIN} minutes or less."
        )
    if room in blocked:
        return False, f"Room {room} is blocked and unavailable."
    end = start + timedelta(minutes=duration_min)
    for b_start, b_end in bookings.get(room, []):
        if start < b_end and b_start < end:
            return False, f"Room {room} is already booked {b_start:%H:%M}-{b_end:%H:%M}."
    return True, f"Room {room} is available {start:%H:%M}-{end:%H:%M}."
