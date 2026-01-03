"""Interactive REPL (Read-Eval-Print Loop) for the calculator.

Provides an interactive session where users can enter multiple
expressions and see results without restarting the program.

Usage:
    python -m main -i
    python -m main --interactive
"""

from calculator.errors import CalculatorError
from calculator.operations import add, divide, multiply, subtract
from calculator.parser import parse_expression

PROMPT = "calc> "
WELCOME_MESSAGE = """
Calculator Interactive Mode
===========================
Enter expressions like: 5 + 3, 10 * 2, 15 / 3
Type 'help' or '?' for help, 'exit' or 'quit' to exit.
"""

HELP_MESSAGE = """
Calculator Help
===============
Supported operations:
  +  Addition       (e.g., 5 + 3)
  -  Subtraction    (e.g., 10 - 4)
  *  Multiplication (e.g., 7 * 6)
  /  Division       (e.g., 20 / 4)

Input format: <number> <operator> <number>
Examples: 5 + 3, -10 * 2, 3.14 / 2, 0.1 + 0.2

Commands:
  help, ?    Show this help message
  exit, quit Exit the calculator
  Ctrl+C     Exit the calculator
  Ctrl+D     Exit the calculator (EOF)
"""

GOODBYE_MESSAGE = "Goodbye!"

# Commands that control the REPL
EXIT_COMMANDS = {"exit", "quit"}
HELP_COMMANDS = {"help", "?"}


def show_help() -> None:
    """Display help information."""
    print(HELP_MESSAGE)


def evaluate_expression(expression: str) -> str:
    """Evaluate a mathematical expression and return the result as a string.

    Args:
        expression: A string like "5 + 3" or "10 / 2"

    Returns:
        The result as a normalized string (trailing zeros removed)

    Raises:
        CalculatorError: If the expression is invalid or operation fails
    """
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

    return output


def run_repl() -> None:
    """Run the interactive REPL loop.

    Displays a welcome message, then continuously prompts for input,
    evaluates expressions, and displays results until the user exits.
    """
    print(WELCOME_MESSAGE)

    while True:
        try:
            # Get input from user
            user_input = input(PROMPT)

            # Handle empty input
            stripped_input = user_input.strip()
            if not stripped_input:
                continue

            # Check for commands (case-insensitive)
            command = stripped_input.lower()

            if command in EXIT_COMMANDS:
                print(GOODBYE_MESSAGE)
                break

            if command in HELP_COMMANDS:
                show_help()
                continue

            # Evaluate expression
            result = evaluate_expression(stripped_input)
            print(result)

        except EOFError:
            # Ctrl+D pressed
            print()  # Newline for clean output
            print(GOODBYE_MESSAGE)
            break

        except KeyboardInterrupt:
            # Ctrl+C pressed
            print()  # Newline for clean output
            print(GOODBYE_MESSAGE)
            break

        except CalculatorError as e:
            print(f"Error: {e}")

        except Exception as e:
            print(f"Unexpected error: {e}")
