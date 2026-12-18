"""PyTest unit tests for small transformation helpers."""
import pandas as pd

def normalize_region(code):
    return code.strip().upper()

def compute_revenue(qty, price):
    if qty is None or price is None:
        return None
    return round(qty * price, 2)

def test_normalize_region():
    assert normalize_region(" de-n ") == "DE-N"
    assert normalize_region("DE-S") == "DE-S"

def test_compute_revenue():
    assert compute_revenue(10, 2.50) == 25.00
    assert compute_revenue(None, 2.50) is None
