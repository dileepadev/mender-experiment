"""Regression test authored by Mender.

Guards the rename of `format_price` to `format_currency` in `invoicing.money`.
Importing a module listed here fails while it still refers to the old name.
"""

from __future__ import annotations

import importlib

MODULES = [
    "invoicing.money",
    "invoicing.reminder",
]


def test_every_call_site_imports() -> None:
    for name in MODULES:
        importlib.import_module(name)
