"""Tests for utils."""
import sys
sys.path.insert(0, '..')
from src.utils import get_items

def test_get_items_with_data():
    result = get_items({'items': [1, 2, 3]})
    assert result == [1, 2, 3]

def test_get_items_empty():
    """This test fails with the bug."""
    result = get_items(None)
    assert result == []  # Fails because get_items returns None
    for item in result:  # Would raise TypeError
        pass
