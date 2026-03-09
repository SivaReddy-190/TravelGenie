def truncate_text(text: str, max_length: int = 100) -> str:
    """Truncate text to max_length and add ellipsis."""
    return text[:max_length] + "..." if len(text) > max_length else text


def format_currency(amount: float) -> str:
    """Format a number as Indian Rupees."""
    return f"₹{amount:,.0f}"


def safe_get(data: dict, *keys, default=None):
    """Safely navigate nested dicts."""
    for key in keys:
        if isinstance(data, dict):
            data = data.get(key, default)
        else:
            return default
    return data
