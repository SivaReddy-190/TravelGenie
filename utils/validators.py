def validate_destination(destination: str) -> tuple[bool, str]:
    """Validate destination input."""
    if not destination or not destination.strip():
        return False, "Please enter a destination."
    if len(destination.strip()) < 2:
        return False, "Destination name is too short."
    return True, ""


def validate_budget(budget: float) -> tuple[bool, str]:
    """Validate budget input."""
    if budget < 500:
        return False, "Budget must be at least ₹500."
    if budget > 10_000_000:
        return False, "Budget seems unrealistically high."
    return True, ""


def validate_days(days: int) -> tuple[bool, str]:
    """Validate trip duration."""
    if days < 1:
        return False, "Trip must be at least 1 day."
    if days > 30:
        return False, "We support trips up to 30 days."
    return True, ""
