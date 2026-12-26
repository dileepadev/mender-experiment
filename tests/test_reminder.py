from decimal import Decimal

from invoicing.invoice import Invoice, Line
from invoicing.reminder import reminder


def test_a_reminder_names_the_amount_and_the_delay():
    invoice = Invoice("Ada", [Line("Tea", Decimal("2.50"), 4)])
    assert reminder(invoice, 1) == "Ada, $10.00 is 1 day overdue."
    assert reminder(invoice, 3) == "Ada, $10.00 is 3 days overdue."
