<!--
  Sync Impact Report
  ===================
  Version change: 0.0.0 → 1.0.0 (initial ratification)

  Modified principles: N/A (initial creation)

  Added sections:
  - Core Principles (4 principles for simple calculator scope)
  - Technology Constraints (Python 3.11+, UV package manager)
  - Development Workflow (TDD, code quality gates)
  - Governance

  Removed sections: N/A (initial)

  Templates validated:
  - .specify/templates/plan-template.md ✅ (Constitution Check section compatible)
  - .specify/templates/spec-template.md ✅ (Requirements structure aligned)
  - .specify/templates/tasks-template.md ✅ (Phase structure compatible)

  Follow-up TODOs: None
-->

# Basic Calculator Constitution

## Core Principles

### I. Arithmetic Accuracy (NON-NEGOTIABLE)

- All four operations (+, −, ×, ÷) MUST produce mathematically correct results
- Division by zero MUST raise a clear, descriptive error
- Floating-point operations MUST use Python's `decimal.Decimal` for precision when
  handling currency or exact decimal arithmetic, or document acceptable precision limits
- No silent failures: every invalid operation MUST produce an explicit error message

### II. Minimal Scope

- The calculator MUST support ONLY addition, subtraction, multiplication, and division
- Advanced functionality (exponents, roots, trigonometry, memory) is explicitly OUT OF SCOPE
- Feature requests beyond the four operations MUST be rejected with clear rationale
- YAGNI: no abstractions, extensions, or "future-proofing" beyond current requirements

### III. Clear Error Handling

- All error messages MUST be user-readable (no raw exceptions exposed to users)
- Error taxonomy:
  - `DivisionByZeroError`: division by zero attempted
  - `InvalidOperationError`: unsupported operation requested
  - `InvalidInputError`: non-numeric or malformed input
- Errors MUST include: what went wrong, what input caused it, and what the user can do

### IV. Test-First Development

- Every feature MUST have tests written BEFORE implementation
- Red-Green-Refactor cycle strictly enforced:
  1. Write failing test
  2. Implement minimal code to pass
  3. Refactor without changing behavior
- Minimum coverage: 100% of public API functions
- Edge cases (zero, negative numbers, large numbers, decimal precision) MUST be tested

## Technology Constraints

- **Language**: Python 3.11 or higher
- **Package Manager**: UV (https://github.com/astral-sh/uv)
- **Testing Framework**: pytest
- **Linting**: ruff (via UV)
- **Formatting**: ruff format (via UV)
- **Type Checking**: pyright or mypy (optional but recommended)
- **Dependencies**: Minimal; prefer standard library where possible

## Development Workflow

### Code Quality Gates

All code MUST pass before merge:

1. `uv run pytest` — all tests pass
2. `uv run ruff check .` — no linting errors
3. `uv run ruff format --check .` — code properly formatted
4. Type annotations on all public functions

### Commit Standards

- Atomic commits: one logical change per commit
- Commit messages: `type: description` format (e.g., `feat: add division operation`)
- No broken commits: every commit MUST pass all quality gates

## Governance

- This constitution supersedes all other development practices for this project
- Amendments require:
  1. Written proposal documenting the change and rationale
  2. Impact assessment on existing code
  3. Update to this document with version increment
- All pull requests MUST verify compliance with these principles
- Complexity additions MUST be justified in writing before implementation

**Version**: 1.0.0 | **Ratified**: 2026-01-04 | **Last Amended**: 2026-01-04
