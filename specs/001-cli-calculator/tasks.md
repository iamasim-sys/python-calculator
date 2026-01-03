# Tasks: CLI Basic Calculator

**Input**: Design documents from `/specs/001-cli-calculator/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Tests**: Included per Constitution Principle IV (Test-First Development - NON-NEGOTIABLE)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Source structure from plan.md: `src/calculator/` module with `operations.py`, `parser.py`, `errors.py`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Initialize UV project with `uv init` in repository root
- [x] T002 Add dev dependencies with `uv add --dev pytest ruff`
- [x] T003 [P] Create project structure: `src/calculator/`, `tests/unit/`, `tests/integration/`
- [x] T004 [P] Create `src/calculator/__init__.py` with package exports
- [x] T005 [P] Configure ruff in `pyproject.toml` for linting and formatting

**Checkpoint**: Project skeleton ready with UV, pytest, and ruff configured

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 Create custom exception classes in `src/calculator/errors.py`:
  - `CalculatorError` (base)
  - `DivisionByZeroError`
  - `InvalidOperationError`
  - `InvalidInputError`
- [x] T007 [P] Create `src/main.py` CLI entry point skeleton (args parsing, error handling wrapper)

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Perform Basic Arithmetic (Priority: P1) MVP

**Goal**: Users can perform +, -, *, / on two integer numbers and get correct results

**Independent Test**: Run `python -m src.main "5 + 3"` and verify output is `8`

### Tests for User Story 1 (TDD - Write FIRST, ensure FAIL)

- [ ] T008 [P] [US1] Unit tests for add, subtract, multiply, divide in `tests/unit/test_operations.py`
- [ ] T009 [P] [US1] Unit tests for integer parsing in `tests/unit/test_parser.py`
- [ ] T010 [P] [US1] Integration test for CLI with integer expressions in `tests/integration/test_cli.py`

### Implementation for User Story 1

- [ ] T011 [P] [US1] Implement `add(a, b)` function in `src/calculator/operations.py`
- [ ] T012 [P] [US1] Implement `subtract(a, b)` function in `src/calculator/operations.py`
- [ ] T013 [P] [US1] Implement `multiply(a, b)` function in `src/calculator/operations.py`
- [ ] T014 [P] [US1] Implement `divide(a, b)` function in `src/calculator/operations.py`
- [ ] T015 [US1] Implement `parse_expression(expr)` for integer expressions in `src/calculator/parser.py`
- [ ] T016 [US1] Wire parser and operations in `src/main.py` for basic integer arithmetic
- [ ] T017 [US1] Verify all US1 tests pass with `uv run pytest tests/ -k "US1 or test_operations or test_parser"`

**Checkpoint**: User Story 1 complete - calculator works with integers

---

## Phase 4: User Story 2 - Handle Decimal Numbers (Priority: P2)

**Goal**: Users can perform calculations with decimal numbers using `decimal.Decimal` for precision

**Independent Test**: Run `python -m src.main "0.1 + 0.2"` and verify output is exactly `0.3`

### Tests for User Story 2 (TDD - Write FIRST, ensure FAIL)

- [ ] T018 [P] [US2] Unit tests for decimal operations in `tests/unit/test_operations.py`
- [ ] T019 [P] [US2] Unit tests for decimal parsing in `tests/unit/test_parser.py`
- [ ] T020 [P] [US2] Integration test for CLI with decimal expressions in `tests/integration/test_cli.py`

### Implementation for User Story 2

- [ ] T021 [US2] Update operations in `src/calculator/operations.py` to use `decimal.Decimal`
- [ ] T022 [US2] Update `parse_expression()` in `src/calculator/parser.py` to handle decimal numbers
- [ ] T023 [US2] Update `src/main.py` to normalize decimal output (remove trailing zeros)
- [ ] T024 [US2] Verify all US2 tests pass and US1 tests still pass

**Checkpoint**: User Story 2 complete - calculator works with decimals precisely

---

## Phase 5: User Story 3 - Handle Negative Numbers (Priority: P3)

**Goal**: Users can perform calculations with negative numbers (e.g., `-5 + 3`, `5 - -3`)

**Independent Test**: Run `python -m src.main "-5 + 3"` and verify output is `-2`

### Tests for User Story 3 (TDD - Write FIRST, ensure FAIL)

- [ ] T025 [P] [US3] Unit tests for negative number operations in `tests/unit/test_operations.py`
- [ ] T026 [P] [US3] Unit tests for negative number parsing in `tests/unit/test_parser.py`
- [ ] T027 [P] [US3] Integration test for CLI with negative expressions in `tests/integration/test_cli.py`

### Implementation for User Story 3

- [ ] T028 [US3] Update regex in `src/calculator/parser.py` to handle negative operands
- [ ] T029 [US3] Handle edge case `5 - -3` (double negative) in parser
- [ ] T030 [US3] Verify all US3 tests pass and US1/US2 tests still pass

**Checkpoint**: User Story 3 complete - calculator works with negative numbers

---

## Phase 6: User Story 4 - Handle Errors Gracefully (Priority: P4)

**Goal**: Users receive clear error messages for invalid inputs

**Independent Test**: Run `python -m src.main "10 / 0"` and verify error message "Cannot divide by zero"

### Tests for User Story 4 (TDD - Write FIRST, ensure FAIL)

- [ ] T031 [P] [US4] Unit tests for error classes in `tests/unit/test_errors.py`
- [ ] T032 [P] [US4] Unit tests for division by zero in `tests/unit/test_operations.py`
- [ ] T033 [P] [US4] Unit tests for invalid input parsing in `tests/unit/test_parser.py`
- [ ] T034 [P] [US4] Integration tests for error scenarios in `tests/integration/test_cli.py`

### Implementation for User Story 4

- [ ] T035 [US4] Add division by zero check in `divide()` raising `DivisionByZeroError` in `src/calculator/operations.py`
- [ ] T036 [US4] Add invalid input handling in parser raising `InvalidInputError` in `src/calculator/parser.py`
- [ ] T037 [US4] Add unsupported operation check raising `InvalidOperationError` in `src/calculator/parser.py`
- [ ] T038 [US4] Update `src/main.py` to catch exceptions and print user-friendly messages to stderr
- [ ] T039 [US4] Verify all US4 tests pass and all previous tests still pass

**Checkpoint**: User Story 4 complete - calculator handles all error cases gracefully

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and cleanup

- [ ] T040 Run full test suite with `uv run pytest tests/ -v`
- [ ] T041 Run linting with `uv run ruff check .`
- [ ] T042 Run formatting check with `uv run ruff format --check .`
- [ ] T043 Verify 100% public API test coverage
- [ ] T044 [P] Add type annotations to all public functions
- [ ] T045 Validate all acceptance scenarios from spec.md manually

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - US1 → US2 → US3 → US4 (sequential by priority)
  - Or parallel if multiple developers available
- **Polish (Phase 7)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational - No dependencies on other stories
- **User Story 2 (P2)**: Builds on US1 (extends integer support to decimals)
- **User Story 3 (P3)**: Builds on US1/US2 (extends parsing to negative numbers)
- **User Story 4 (P4)**: Can technically run in parallel but logically after core functionality

### Within Each User Story (TDD Flow)

1. Write tests FIRST → verify they FAIL
2. Implement minimal code to pass tests
3. Refactor if needed
4. Verify all tests pass before moving to next story

### Parallel Opportunities

Within each phase, tasks marked [P] can run in parallel:
- Phase 1: T003, T004, T005 can run in parallel
- Phase 2: T006, T007 can run in parallel
- Each US: All test tasks [P] can run in parallel; all operation implementation tasks [P] can run in parallel

---

## Parallel Example: User Story 1

```bash
# Launch all tests for US1 together (TDD - write first):
Task: "T008 Unit tests for add, subtract, multiply, divide"
Task: "T009 Unit tests for integer parsing"
Task: "T010 Integration test for CLI"

# After tests fail, launch all operation implementations together:
Task: "T011 Implement add(a, b)"
Task: "T012 Implement subtract(a, b)"
Task: "T013 Implement multiply(a, b)"
Task: "T014 Implement divide(a, b)"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: `python -m src.main "5 + 3"` outputs `8`
5. MVP ready for demo

### Incremental Delivery

1. Setup + Foundational → Foundation ready
2. Add User Story 1 → Test → MVP (integer arithmetic)
3. Add User Story 2 → Test → Decimal support
4. Add User Story 3 → Test → Negative numbers
5. Add User Story 4 → Test → Error handling
6. Polish → Production ready

---

## Summary

| Metric | Count |
|--------|-------|
| Total Tasks | 45 |
| Setup Tasks | 5 |
| Foundational Tasks | 2 |
| US1 Tasks | 10 |
| US2 Tasks | 7 |
| US3 Tasks | 6 |
| US4 Tasks | 9 |
| Polish Tasks | 6 |
| Parallel Opportunities | 28 tasks marked [P] |

**MVP Scope**: Phase 1-3 (17 tasks) delivers working integer calculator
