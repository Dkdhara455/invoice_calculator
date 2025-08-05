# src/invoice/core.py

from .tax import calculate_tax

def calculate_invoice(subtotal: float, tax_rate: float) -> dict:
    tax = calculate_tax(subtotal, tax_rate)
    total = round(subtotal + tax, 2)

    return {
        "subtotal": subtotal,
        "tax": tax,
        "total": total
    }
