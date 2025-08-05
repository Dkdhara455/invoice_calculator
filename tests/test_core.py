# tests/test_core.py

from src.invoice.core import calculate_invoice

def test_calculate_invoice():
    invoice = calculate_invoice(1000, 0.18)
    assert invoice["tax"] == 180.0
    assert invoice["total"] == 1180.0
