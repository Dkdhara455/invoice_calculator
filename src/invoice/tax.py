# src/invoice/tax.py

def calculate_tax(amount: float, tax_rate: float) -> float:
    """Calculate tax on given amount."""
    return round(amount * tax_rate, 2)
