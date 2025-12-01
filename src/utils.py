"""Utility functions."""

def get_items(data):
    """Return items from data, or empty list if none."""
    if not data:
        return None  # BUG: Should return []
    return data.get('items', [])
