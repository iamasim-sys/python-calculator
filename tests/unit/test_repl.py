"""Unit tests for the REPL module."""

import pytest
from io import StringIO
from unittest.mock import patch

from calculator.repl import (
    evaluate_expression,
    show_help,
    run_repl,
    WELCOME_MESSAGE,
    HELP_MESSAGE,
    GOODBYE_MESSAGE,
    PROMPT,
)
from calculator.errors import CalculatorError, InvalidInputError


class TestEvaluateExpression:
    """Tests for the evaluate_expression function."""

    # US1: Basic expression evaluation
    def test_addition(self):
        """Test addition expression."""
        assert evaluate_expression("5 + 3") == "8"

    def test_subtraction(self):
        """Test subtraction expression."""
        assert evaluate_expression("10 - 4") == "6"

    def test_multiplication(self):
        """Test multiplication expression."""
        assert evaluate_expression("7 * 6") == "42"

    def test_division(self):
        """Test division expression."""
        assert evaluate_expression("20 / 4") == "5"

    def test_decimal_result(self):
        """Test expression with decimal result."""
        assert evaluate_expression("10 / 4") == "2.5"

    def test_trailing_zeros_removed(self):
        """Test that trailing zeros are removed."""
        assert evaluate_expression("3.0 + 3.0") == "6"


class TestShowHelp:
    """Tests for the show_help function."""

    # US3: Help command
    def test_show_help_prints_help_message(self, capsys):
        """Test that show_help prints the help message."""
        show_help()
        captured = capsys.readouterr()
        assert "Calculator Help" in captured.out
        assert "Supported operations" in captured.out


class TestRunRepl:
    """Tests for the run_repl function."""

    # US1: Interactive mode argument parsing is tested via integration
    # US1: REPL loop with expressions
    def test_repl_evaluates_expression(self, capsys):
        """Test REPL evaluates a single expression and exits."""
        with patch("builtins.input", side_effect=["5 + 3", "exit"]):
            run_repl()

        captured = capsys.readouterr()
        assert "8" in captured.out
        assert GOODBYE_MESSAGE in captured.out

    def test_repl_multiple_expressions(self, capsys):
        """Test REPL evaluates multiple expressions."""
        with patch("builtins.input", side_effect=["5 + 3", "10 * 2", "exit"]):
            run_repl()

        captured = capsys.readouterr()
        assert "8" in captured.out
        assert "20" in captured.out

    # US2: Exit commands
    def test_repl_exit_command(self, capsys):
        """Test REPL exits on 'exit' command."""
        with patch("builtins.input", side_effect=["exit"]):
            run_repl()

        captured = capsys.readouterr()
        assert GOODBYE_MESSAGE in captured.out

    def test_repl_quit_command(self, capsys):
        """Test REPL exits on 'quit' command."""
        with patch("builtins.input", side_effect=["quit"]):
            run_repl()

        captured = capsys.readouterr()
        assert GOODBYE_MESSAGE in captured.out

    def test_repl_exit_case_insensitive(self, capsys):
        """Test exit command is case-insensitive."""
        with patch("builtins.input", side_effect=["EXIT"]):
            run_repl()

        captured = capsys.readouterr()
        assert GOODBYE_MESSAGE in captured.out

    # US2: Keyboard interrupt handling
    def test_repl_handles_keyboard_interrupt(self, capsys):
        """Test REPL handles Ctrl+C gracefully."""
        with patch("builtins.input", side_effect=KeyboardInterrupt):
            run_repl()

        captured = capsys.readouterr()
        assert GOODBYE_MESSAGE in captured.out

    # US2: EOF handling
    def test_repl_handles_eof(self, capsys):
        """Test REPL handles Ctrl+D (EOF) gracefully."""
        with patch("builtins.input", side_effect=EOFError):
            run_repl()

        captured = capsys.readouterr()
        assert GOODBYE_MESSAGE in captured.out

    # US3: Help command
    def test_repl_help_command(self, capsys):
        """Test REPL shows help on 'help' command."""
        with patch("builtins.input", side_effect=["help", "exit"]):
            run_repl()

        captured = capsys.readouterr()
        assert "Calculator Help" in captured.out

    def test_repl_question_mark_command(self, capsys):
        """Test REPL shows help on '?' command."""
        with patch("builtins.input", side_effect=["?", "exit"]):
            run_repl()

        captured = capsys.readouterr()
        assert "Calculator Help" in captured.out

    # Edge cases
    def test_repl_empty_input(self, capsys):
        """Test REPL handles empty input gracefully."""
        with patch("builtins.input", side_effect=["", "exit"]):
            run_repl()

        captured = capsys.readouterr()
        assert GOODBYE_MESSAGE in captured.out
        # Should not show any error for empty input

    def test_repl_whitespace_only_input(self, capsys):
        """Test REPL handles whitespace-only input gracefully."""
        with patch("builtins.input", side_effect=["   ", "exit"]):
            run_repl()

        captured = capsys.readouterr()
        assert GOODBYE_MESSAGE in captured.out

    def test_repl_shows_welcome_message(self, capsys):
        """Test REPL shows welcome message on start."""
        with patch("builtins.input", side_effect=["exit"]):
            run_repl()

        captured = capsys.readouterr()
        assert "Calculator Interactive Mode" in captured.out

    def test_repl_handles_calculator_error(self, capsys):
        """Test REPL handles calculator errors gracefully."""
        with patch("builtins.input", side_effect=["invalid", "exit"]):
            run_repl()

        captured = capsys.readouterr()
        assert "Error:" in captured.out
        assert GOODBYE_MESSAGE in captured.out
