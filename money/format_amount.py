"""Format integer cents as a human-readable amount."""


def format_amount(cents: int, symbol: str = "$") -> str:
    """Format integer cents with thousands separators and two decimals.

    >>> format_amount(123456)
    '$1,234.56'
    >>> format_amount(5)
    '$0.05'
    >>> format_amount(-5)
    '-$0.05'
    >>> format_amount(100, symbol="EUR ")
    'EUR 1.00'
    """
    sign = "-" if cents < 0 else ""
    units, frac = divmod(abs(cents), 100)
    return f"{sign}{symbol}{units:,}.{frac:02d}"
