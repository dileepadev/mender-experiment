"""Invoices and their totals."""

from dataclasses import dataclass, field
from decimal import Decimal

from invoicing.money import to_cents


@dataclass(frozen=True)
class Line:
    """One thing being charged for."""

    description: str
    unit_price: Decimal
    quantity: int = 1

    @property
    def amount(self) -> Decimal:
        """The price of the whole line."""
        return self.unit_price * self.quantity


@dataclass
class Invoice:
    """What one customer owes."""

    customer: str
    lines: list[Line] = field(default_factory=list)
    tax_rate: Decimal = Decimal("0")
    discount: Decimal = Decimal("0")

    @property
    def subtotal(self) -> Decimal:
        """Every line added up, before any discount or tax."""
        return sum((line.amount for line in self.lines), Decimal("0"))

    @property
    def total(self) -> Decimal:
        """What the customer pays. The discount comes off before tax is added."""
        return to_cents((self.subtotal - self.discount) * (1 + self.tax_rate))
