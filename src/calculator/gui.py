"""Desktop GUI for the calculator using PySide6.

Provides a clickable calculator interface with number buttons,
operator buttons, and a display.
"""

import sys
from decimal import Decimal, InvalidOperation

from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QApplication,
    QGridLayout,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from calculator.errors import CalculatorError
from calculator.operations import add, divide, multiply, subtract


class CalculatorWindow(QMainWindow):
    """Main calculator window with buttons and display."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculator")
        self.setFixedSize(300, 400)

        # Current input state
        self.current_input = ""
        self.first_operand = None
        self.operator = None
        self.waiting_for_second = False

        self._setup_ui()

    def _setup_ui(self):
        """Set up the user interface."""
        # Central widget and main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(10, 10, 10, 10)

        # Display
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.display.setFont(QFont("Arial", 24))
        self.display.setFixedHeight(60)
        self.display.setText("0")
        self.display.setStyleSheet("""
            QLineEdit {
                background-color: #2d2d2d;
                color: white;
                border: 2px solid #555;
                border-radius: 5px;
                padding: 5px;
            }
        """)
        main_layout.addWidget(self.display)

        # Button grid
        button_layout = QGridLayout()
        button_layout.setSpacing(5)

        # Button definitions: (text, row, col, colspan, style)
        buttons = [
            ("C", 0, 0, 1, "clear"),
            ("±", 0, 1, 1, "function"),
            ("%", 0, 2, 1, "function"),
            ("÷", 0, 3, 1, "operator"),
            ("7", 1, 0, 1, "number"),
            ("8", 1, 1, 1, "number"),
            ("9", 1, 2, 1, "number"),
            ("×", 1, 3, 1, "operator"),
            ("4", 2, 0, 1, "number"),
            ("5", 2, 1, 1, "number"),
            ("6", 2, 2, 1, "number"),
            ("−", 2, 3, 1, "operator"),
            ("1", 3, 0, 1, "number"),
            ("2", 3, 1, 1, "number"),
            ("3", 3, 2, 1, "number"),
            ("+", 3, 3, 1, "operator"),
            ("0", 4, 0, 2, "number"),
            (".", 4, 2, 1, "number"),
            ("=", 4, 3, 1, "equals"),
        ]

        # Style definitions
        styles = {
            "number": """
                QPushButton {
                    background-color: #505050;
                    color: white;
                    border: none;
                    border-radius: 5px;
                    font-size: 18px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #606060;
                }
                QPushButton:pressed {
                    background-color: #707070;
                }
            """,
            "operator": """
                QPushButton {
                    background-color: #ff9500;
                    color: white;
                    border: none;
                    border-radius: 5px;
                    font-size: 18px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #ffaa33;
                }
                QPushButton:pressed {
                    background-color: #cc7700;
                }
            """,
            "function": """
                QPushButton {
                    background-color: #a5a5a5;
                    color: black;
                    border: none;
                    border-radius: 5px;
                    font-size: 18px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #b5b5b5;
                }
                QPushButton:pressed {
                    background-color: #959595;
                }
            """,
            "clear": """
                QPushButton {
                    background-color: #a5a5a5;
                    color: black;
                    border: none;
                    border-radius: 5px;
                    font-size: 18px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #b5b5b5;
                }
                QPushButton:pressed {
                    background-color: #959595;
                }
            """,
            "equals": """
                QPushButton {
                    background-color: #ff9500;
                    color: white;
                    border: none;
                    border-radius: 5px;
                    font-size: 18px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #ffaa33;
                }
                QPushButton:pressed {
                    background-color: #cc7700;
                }
            """,
        }

        # Create buttons
        for text, row, col, colspan, style in buttons:
            button = QPushButton(text)
            button.setFixedHeight(60)
            button.setStyleSheet(styles[style])
            button.clicked.connect(lambda checked, t=text: self._on_button_click(t))
            button_layout.addWidget(button, row, col, 1, colspan)

        main_layout.addLayout(button_layout)

        # Set dark background
        self.setStyleSheet("background-color: #1c1c1c;")

    def _on_button_click(self, text: str):
        """Handle button clicks."""
        if text.isdigit() or text == ".":
            self._handle_digit(text)
        elif text in ("+", "−", "×", "÷"):
            self._handle_operator(text)
        elif text == "=":
            self._handle_equals()
        elif text == "C":
            self._handle_clear()
        elif text == "±":
            self._handle_negate()
        elif text == "%":
            self._handle_percent()

    def _handle_digit(self, digit: str):
        """Handle digit or decimal point input."""
        if self.waiting_for_second:
            self.current_input = ""
            self.waiting_for_second = False

        # Prevent multiple decimal points
        if digit == "." and "." in self.current_input:
            return

        # Prevent leading zeros (except for decimals)
        if self.current_input == "0" and digit != ".":
            self.current_input = digit
        else:
            self.current_input += digit

        self.display.setText(self.current_input or "0")

    def _handle_operator(self, op: str):
        """Handle operator button click."""
        if self.current_input:
            if self.first_operand is not None and self.operator:
                self._calculate()
            self.first_operand = Decimal(self.current_input)

        # Map display operators to actual operators
        op_map = {"+": "+", "−": "-", "×": "*", "÷": "/"}
        self.operator = op_map.get(op, op)
        self.waiting_for_second = True

    def _handle_equals(self):
        """Handle equals button click."""
        if self.first_operand is not None and self.operator and self.current_input:
            self._calculate()
            self.operator = None

    def _calculate(self):
        """Perform the calculation."""
        try:
            second_operand = Decimal(self.current_input)

            operations = {
                "+": add,
                "-": subtract,
                "*": multiply,
                "/": divide,
            }

            result = operations[self.operator](self.first_operand, second_operand)

            # Format result
            result_str = str(result)
            if "." in result_str:
                result_str = result_str.rstrip("0").rstrip(".")

            self.display.setText(result_str)
            self.current_input = result_str
            self.first_operand = Decimal(result_str)
            self.waiting_for_second = True

        except CalculatorError:
            self.display.setText("Error")
            self.current_input = ""
            self.first_operand = None
            self.operator = None
        except (InvalidOperation, ValueError):
            self.display.setText("Error")
            self.current_input = ""
            self.first_operand = None
            self.operator = None

    def _handle_clear(self):
        """Clear all state."""
        self.current_input = ""
        self.first_operand = None
        self.operator = None
        self.waiting_for_second = False
        self.display.setText("0")

    def _handle_negate(self):
        """Toggle positive/negative."""
        if self.current_input and self.current_input != "0":
            if self.current_input.startswith("-"):
                self.current_input = self.current_input[1:]
            else:
                self.current_input = "-" + self.current_input
            self.display.setText(self.current_input)

    def _handle_percent(self):
        """Convert current value to percentage."""
        if self.current_input:
            try:
                value = Decimal(self.current_input) / 100
                result_str = str(value)
                if "." in result_str:
                    result_str = result_str.rstrip("0").rstrip(".")
                self.current_input = result_str
                self.display.setText(result_str)
            except (InvalidOperation, ValueError):
                pass


def run_gui():
    """Run the calculator GUI application."""
    app = QApplication(sys.argv)
    window = CalculatorWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    run_gui()
