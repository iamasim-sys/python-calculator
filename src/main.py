"""CLI entry point for the calculator.

Usage:
    Single expression mode:
        python -m main "5 + 3"
        python -m main 5 + 3

    Interactive mode:
        python -m main -i
        python -m main --interactive

    GUI mode:
        python -m main --gui
        python -m main -g

Input format: <number> <operator> <number>
Supported operators: +, -, *, /
"""

import sys

from calculator.errors import CalculatorError


def run_single_expression(expression: str) -> int:
    """Evaluate a single expression and print the result.

    Args:
        expression: The mathematical expression to evaluate

    Returns:
        0 on success, 1 on error
    """
    try:
        from calculator.operations import add, divide, multiply, subtract
        from calculator.parser import parse_expression

        operand1, operator, operand2 = parse_expression(expression)

        operations = {
            "+": add,
            "-": subtract,
            "*": multiply,
            "/": divide,
        }

        result = operations[operator](operand1, operand2)

        # Normalize output: remove trailing zeros for clean display
        output = str(result)
        if "." in output:
            output = output.rstrip("0").rstrip(".")

        print(output)
        return 0

    except CalculatorError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1


def main() -> int:
    """Main entry point for the calculator CLI.

    Supports three modes:
    1. Single expression mode: python -m main "5 + 3"
    2. Interactive mode: python -m main -i
    3. GUI mode: python -m main --gui

    Returns:
        0 on success, 1 on error
    """
    if len(sys.argv) < 2:
        print("Error: No expression provided", file=sys.stderr)
        print("Usage: python -m main '<number> <operator> <number>'", file=sys.stderr)
        print("       python -m main -i    (interactive CLI mode)", file=sys.stderr)
        print("       python -m main --gui (desktop GUI mode)", file=sys.stderr)
        return 1

    # Check for GUI mode flag
    if sys.argv[1] in ("-g", "--gui"):
        from calculator.gui import run_gui

        run_gui()
        return 0

    # Check for interactive mode flag
    if sys.argv[1] in ("-i", "--interactive"):
        from calculator.repl import run_repl

        run_repl()
        return 0

    # Single expression mode
    expression = " ".join(sys.argv[1:])
    return run_single_expression(expression)


if __name__ == "__main__":
    sys.exit(main())
