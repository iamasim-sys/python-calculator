"""Custom exception classes for the calculator.

Error taxonomy per Constitution Principle III:
- CalculatorError: Base exception for all calculator errors
- DivisionByZeroError: Division by zero attempted
- InvalidOperationError: Unsupported operation requested
- InvalidInputError: Non-numeric or malformed input
"""


class CalculatorError(Exception):
    """Base exception for all calculator errors.

    All calculator-specific exceptions inherit from this class,
    allowing for easy catching of any calculator error.
    """

    pass


class DivisionByZeroError(CalculatorError):
    """Raised when division by zero is attempted.

    Error message: "Cannot divide by zero"
    """

    def __init__(self, message: str = "Cannot divide by zero") -> None:
        super().__init__(message)


class InvalidOperationError(CalculatorError):
    """Raised when an unsupported operation is requested.

    Error message: "Unsupported operation: {operator}"
    Only +, -, *, / are supported.
    """

    def __init__(self, operator: str) -> None:
        message = f"Unsupported operation: {operator}"
        super().__init__(message)
        self.operator = operator


class InvalidInputError(CalculatorError):
    """Raised when non-numeric or malformed input is provided.

    Error message: "Invalid input: {details}"
    """

    def __init__(self, details: str) -> None:
        message = f"Invalid input: {details}"
        super().__init__(message)
        self.details = details
