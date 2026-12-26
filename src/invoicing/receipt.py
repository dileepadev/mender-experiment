"""Rendering a paid invoice."""

from invoicing.invoice import Invoice
from invoicing.money import format_price


def render_receipt(invoice: Invoice) -> str:
    """Render an invoice as plain text, one line per item."""
    rows = [f"Receipt for {invoice.customer}"]
    rows += [
        f"{line.quantity} x {line.description}: {format_price(line.amount)}"
        for line in invoice.lines
    ]
    rows.append(f"Total: {format_price(invoice.total)}")
    return "\n".join(rows)
