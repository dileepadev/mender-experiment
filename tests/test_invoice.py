from decimal import Decimal

from invoicing.invoice import Invoice, Line


def test_an_empty_invoice_costs_nothing():
    assert Invoice("Ada").total == Decimal("0.00")


def test_quantities_multiply_the_unit_price():
    assert Invoice("Ada", [Line("Tea", Decimal("2.50"), 4)]).subtotal == Decimal("10.00")


def test_the_discount_comes_off_before_tax():
    invoice = Invoice(
        "Ada",
        [Line("Consulting", Decimal("100"))],
        tax_rate=Decimal("0.10"),
        discount=Decimal("20"),
    )
    assert invoice.total == Decimal("88.00")
