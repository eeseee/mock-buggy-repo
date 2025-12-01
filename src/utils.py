"""Utility functions."""

def get_items(data):
    """Return items from data, or empty list if none."""
    if not data:
        return []  # FIXED: Return empty list instead of None
    return data.get('items', [])
