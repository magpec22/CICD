"""Module for converting natural numbers (0-100) to binary."""


def to_binary(number: int) -> str:
    """Convert a natural number in range 0-100 to its binary representation.

    Args:
        number: A natural number from 0 to 100 (inclusive).

    Returns:
        Binary representation as a string (without the '0b' prefix).

    Raises:
        TypeError: If the number is not an integer (has a decimal part).
        ValueError: If the number is outside the 0-100 range.
    """
    if isinstance(number, bool) or not isinstance(number, int):
        raise TypeError("Number must be a natural integer without a decimal part.")
    if number < 0 or number > 100:
        raise ValueError("Number must be in range 0 to 100 (inclusive).")
    return bin(number)[2:]
