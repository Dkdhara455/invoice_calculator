# main.py

from src.invoice.core import calculate_invoice

if __name__ == "__main__":
    subtotal = float(input("Enter subtotal: "))
    tax_rate = float(input("Enter tax rate (e.g., 0.18 for 18%): "))

    invoice = calculate_invoice(subtotal, tax_rate)

    print("\nInvoice Summary")
    print("---------------")
    print(f"Subtotal: ₹{invoice['subtotal']}")
    print(f"Tax:      ₹{invoice['tax']}")
    print(f"Total:    ₹{invoice['total']}")
