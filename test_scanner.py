import pytest
import scanner

def test_binary_search():
    scanner.arr = ["flask", "numpy", "requests"]
    scanner.count = 3
    result = scanner.binary_search("numpy")
    assert result == []


def test_binary_search_not_found():
    scanner.arr = ["flask", "numpy", "requests"]
    scanner.count = 3
    result = scanner.binary_search("reqeusts")
    assert result == ["reqeusts"]


def test_finder():
    scanner.arr = ["flask", "numpy", "requests"]
    result = scanner.finder("reqeusts")
    assert result == "requests"

def test_finder_empty():
    scanner.arr = []
    result = scanner.finder("requests")
    assert result is None