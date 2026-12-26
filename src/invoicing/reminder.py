"""Chasing an unpaid invoice."""

from invoicing.invoice import Invoice
from invoicing.money import format_price


def reminder(invoice: Invoice, days_late: int) -> str:
    """Write a one-line reminder for an overdue invoice."""
    days = "day" if days_late == 1 else "days"
    return f"{invoice.customer}, {format_price(invoice.total)} is {days_late} {days} overdue."
