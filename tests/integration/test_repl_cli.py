"""Integration tests for the REPL CLI."""

import subprocess
import sys
from pathlib import Path


# Get the project root directory
PROJECT_ROOT = Path(__file__).parent.parent.parent


class TestReplCli:
    """Integration tests for REPL command-line interface."""

    def run_calculator(self, *args, input_text=None):
        """Run the calculator with given arguments and optional input."""
        cmd = [sys.executable, "-m", "main"] + list(args)
        result = subprocess.run(
            cmd,
            cwd=PROJECT_ROOT / "src",
            input=input_text,
            capture_output=True,
            text=True,
            timeout=5,
        )
        return result

    # US1: Interactive mode with -i flag
    def test_interactive_mode_short_flag(self):
        """Test starting REPL with -i flag."""
        result = self.run_calculator("-i", input_text="5 + 3\nexit\n")

        assert result.returncode == 0
        assert "Calculator Interactive Mode" in result.stdout
        assert "8" in result.stdout
        assert "Goodbye" in result.stdout

    def test_interactive_mode_long_flag(self):
        """Test starting REPL with --interactive flag."""
        result = self.run_calculator("--interactive", input_text="10 * 2\nexit\n")

        assert result.returncode == 0
        assert "20" in result.stdout
        assert "Goodbye" in result.stdout

    def test_interactive_multiple_calculations(self):
        """Test multiple calculations in one session."""
        result = self.run_calculator(
            "-i", input_text="5 + 3\n10 - 4\n7 * 6\n20 / 4\nexit\n"
        )

        assert result.returncode == 0
        assert "8" in result.stdout
        assert "6" in result.stdout
        assert "42" in result.stdout
        assert "5" in result.stdout

    # US2: Exit commands
    def test_exit_command(self):
        """Test exit command terminates REPL."""
        result = self.run_calculator("-i", input_text="exit\n")

        assert result.returncode == 0
        assert "Goodbye" in result.stdout

    def test_quit_command(self):
        """Test quit command terminates REPL."""
        result = self.run_calculator("-i", input_text="quit\n")

        assert result.returncode == 0
        assert "Goodbye" in result.stdout

    # US3: Help command
    def test_help_command(self):
        """Test help command shows instructions."""
        result = self.run_calculator("-i", input_text="help\nexit\n")

        assert result.returncode == 0
        assert "Calculator Help" in result.stdout
        assert "Supported operations" in result.stdout

    def test_question_mark_help(self):
        """Test ? shows help."""
        result = self.run_calculator("-i", input_text="?\nexit\n")

        assert result.returncode == 0
        assert "Calculator Help" in result.stdout

    # Backward compatibility: single-expression mode
    def test_single_expression_mode_still_works(self):
        """Test that non-interactive mode still works."""
        result = self.run_calculator("5 + 3")

        assert result.returncode == 0
        assert "8" in result.stdout

    def test_single_expression_with_quotes(self):
        """Test single expression in quotes."""
        result = self.run_calculator("10 * 5")

        assert result.returncode == 0
        assert "50" in result.stdout

    # Error handling in REPL
    def test_repl_handles_invalid_expression(self):
        """Test REPL shows error for invalid expression and continues."""
        result = self.run_calculator("-i", input_text="invalid\n5 + 3\nexit\n")

        assert result.returncode == 0
        assert "Error:" in result.stdout
        assert "8" in result.stdout  # Should continue after error
