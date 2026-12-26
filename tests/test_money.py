from decimal import Decimal

import pytest

from invoicing import money


def test_halves_round_up():
    assert money.to_cents(Decimal("0.125")) == Decimal("0.13")


@pytest.mark.parametrize(
    ("amount", "expected"), [("5", "$5.00"), ("1234.5", "$1,234.50"), ("0", "$0.00")]
)
def test_prices_have_two_decimals_and_separators(amount, expected):
    assert money.format_currency(Decimal(amount)) == expected
