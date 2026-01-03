"""Expression parser for the calculator.

Parses input expressions of the form: <number> <operator> <number>
Supports integers, decimals, and negative numbers.
"""

import re
from decimal import Decimal, InvalidOperation

from calculator.errors import InvalidInputError, InvalidOperationError

# Regex pattern for expression parsing
# Matches: negative sign (opt), digits with decimal (opt), operator, same pattern
EXPRESSION_PATTERN = re.compile(r"^\s*(-?\d+\.?\d*)\s*([\+\-\*\/])\s*(-?\d+\.?\d*)\s*$")

SUPPORTED_OPERATORS = {"+", "-", "*", "/"}


def parse_expression(expression: str) -> tuple[Decimal, str, Decimal]:
    """Parse a mathematical expression into operands and operator.

    Args:
        expression: A string like "5 + 3" or "-10 * 2.5"

    Returns:
        A tuple of (operand1, operator, operand2) where operands are Decimal

    Raises:
        InvalidInputError: If the expression format is invalid or contains
            non-numeric values
        InvalidOperationError: If the operator is not supported
    """
    if not expression or not expression.strip():
        raise InvalidInputError("empty expression")

    match = EXPRESSION_PATTERN.match(expression)
    if not match:
        raise InvalidInputError(
            f"cannot parse '{expression}'. "
            "Expected format: <number> <operator> <number>"
        )

    operand1_str, operator, operand2_str = match.groups()

    # Validate operator
    if operator not in SUPPORTED_OPERATORS:
        raise InvalidOperationError(operator)

    # Convert to Decimal
    try:
        operand1 = Decimal(operand1_str)
        operand2 = Decimal(operand2_str)
    except InvalidOperation as e:
        raise InvalidInputError(f"invalid number format: {e}") from e

    return operand1, operator, operand2
