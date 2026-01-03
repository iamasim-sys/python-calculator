"""Core arithmetic operations for the calculator.

All operations use decimal.Decimal for precision as mandated by
Constitution Principle I (Arithmetic Accuracy).
"""

from decimal import Decimal

from calculator.errors import DivisionByZeroError


def add(a: Decimal, b: Decimal) -> Decimal:
    """Add two numbers.

    Args:
        a: First operand
        b: Second operand

    Returns:
        The sum of a and b
    """
    return a + b


def subtract(a: Decimal, b: Decimal) -> Decimal:
    """Subtract two numbers.

    Args:
        a: First operand
        b: Second operand

    Returns:
        The difference (a - b)
    """
    return a - b


def multiply(a: Decimal, b: Decimal) -> Decimal:
    """Multiply two numbers.

    Args:
        a: First operand
        b: Second operand

    Returns:
        The product of a and b
    """
    return a * b


def divide(a: Decimal, b: Decimal) -> Decimal:
    """Divide two numbers.

    Args:
        a: Dividend
        b: Divisor

    Returns:
        The quotient (a / b)

    Raises:
        DivisionByZeroError: If b is zero
    """
    if b == 0:
        raise DivisionByZeroError()
    return a / b
