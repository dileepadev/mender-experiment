from decimal import Decimal

from invoicing.invoice import Invoice, Line
from invoicing.receipt import render_receipt


def test_a_receipt_lists_every_line_and_the_total():
    invoice = Invoice("Ada", [Line("Tea", Decimal("2.50"), 4), Line("Cake", Decimal("3"))])
    assert render_receipt(invoice).splitlines() == [
        "Receipt for Ada",
        "4 x Tea: $10.00",
        "1 x Cake: $3.00",
        "Total: $13.00",
    ]
