from decimal import Decimal, ROUND_HALF_UP


def to_cents(amount) -> int:
    """Convert a decimal amount (str, int or Decimal) to integer cents.

    Rounds half away from zero.

    >>> to_cents("12.34")
    1234
    >>> to_cents(5)
    500
    >>> to_cents("-0.005")
    -1
    >>> to_cents("0.125")
    13
    """
    return int(Decimal(str(amount)).quantize(Decimal("0.01"), ROUND_HALF_UP) * 100)
