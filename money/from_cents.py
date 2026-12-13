from decimal import Decimal


def from_cents(cents: int) -> Decimal:
    """Convert an integer number of cents to an exact Decimal amount.

    >>> from_cents(1234)
    Decimal('12.34')
    >>> from_cents(-5)
    Decimal('-0.05')
    >>> from_cents(0)
    Decimal('0.00')
    """
    return Decimal(cents).scaleb(-2)
