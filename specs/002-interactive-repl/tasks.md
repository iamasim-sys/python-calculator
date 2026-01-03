# Tasks: Interactive REPL Mode

**Input**: Design documents from `/specs/002-interactive-repl/`
**Prerequisites**: Completed calculator core from `001-cli-calculator`

**Tests**: Included per Constitution Principle IV (Test-First Development)

**Organization**: Tasks grouped by user story for independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3)

---

## Phase 1: Setup

**Purpose**: Prepare REPL module structure

- [x] T001 Create `src/calculator/repl.py` module file
- [x] T002 [P] Create `tests/unit/test_repl.py` test file
- [x] T003 [P] Create `tests/integration/test_repl_cli.py` integration test file

**Checkpoint**: REPL module structure ready

---

## Phase 2: User Story 1 - Start and Use Interactive Mode (Priority: P1) MVP

**Goal**: Users can start REPL with `-i` flag and perform multiple calculations

**Independent Test**: Run `python -m main -i`, enter `5 + 3`, verify `8`, enter `10 / 2`, verify `5`

### Tests for User Story 1 (TDD - Write FIRST)

- [x] T004 [P] [US1] Unit test for REPL loop function in `tests/unit/test_repl.py`
- [x] T005 [P] [US1] Unit test for `-i` / `--interactive` argument parsing in `tests/unit/test_repl.py`
- [x] T006 [P] [US1] Integration test for interactive session in `tests/integration/test_repl_cli.py`

### Implementation for User Story 1

- [x] T007 [US1] Implement `run_repl()` loop function in `src/calculator/repl.py`
- [x] T008 [US1] Add welcome message display at REPL start in `src/calculator/repl.py`
- [x] T009 [US1] Add prompt display (`calc> `) in `src/calculator/repl.py`
- [x] T010 [US1] Integrate expression evaluation using existing parser/operations in `src/calculator/repl.py`
- [x] T011 [US1] Update `src/main.py` to handle `-i` / `--interactive` flag
- [x] T012 [US1] Verify US1 tests pass with `uv run pytest tests/ -k "US1 or test_repl"`

**Checkpoint**: REPL MVP working - can enter expressions and get results

---

## Phase 3: User Story 2 - Exit Interactive Mode (Priority: P2)

**Goal**: Users can gracefully exit using `exit`, `quit`, Ctrl+C, or Ctrl+D

**Independent Test**: Start REPL, type `exit`, verify clean termination with goodbye message

### Tests for User Story 2 (TDD - Write FIRST)

- [x] T013 [P] [US2] Unit test for `exit` and `quit` commands in `tests/unit/test_repl.py`
- [x] T014 [P] [US2] Unit test for KeyboardInterrupt handling in `tests/unit/test_repl.py`
- [x] T015 [P] [US2] Unit test for EOF handling in `tests/unit/test_repl.py`

### Implementation for User Story 2

- [x] T016 [US2] Add `exit` and `quit` command detection in `src/calculator/repl.py`
- [x] T017 [US2] Add goodbye message on exit in `src/calculator/repl.py`
- [x] T018 [US2] Add KeyboardInterrupt (Ctrl+C) handler in `src/calculator/repl.py`
- [x] T019 [US2] Add EOFError (Ctrl+D) handler in `src/calculator/repl.py`
- [x] T020 [US2] Verify US2 tests pass and US1 tests still pass

**Checkpoint**: All exit methods work gracefully

---

## Phase 4: User Story 3 - Display Help in REPL (Priority: P3)

**Goal**: Users can type `help` or `?` to see usage instructions

**Independent Test**: Start REPL, type `help`, verify instructions displayed

### Tests for User Story 3 (TDD - Write FIRST)

- [x] T021 [P] [US3] Unit test for `help` command in `tests/unit/test_repl.py`
- [x] T022 [P] [US3] Unit test for `?` command in `tests/unit/test_repl.py`

### Implementation for User Story 3

- [x] T023 [US3] Implement `show_help()` function in `src/calculator/repl.py`
- [x] T024 [US3] Add `help` and `?` command detection in `src/calculator/repl.py`
- [x] T025 [US3] Verify US3 tests pass and all previous tests still pass

**Checkpoint**: Help command fully functional

---

## Phase 5: Polish & Edge Cases

**Purpose**: Handle edge cases and ensure backward compatibility

- [x] T026 Handle empty input (return to prompt silently) in `src/calculator/repl.py`
- [x] T027 Handle whitespace-only input in `src/calculator/repl.py`
- [x] T028 Verify single-expression mode (without `-i`) still works in `src/main.py`
- [x] T029 Run full test suite: `uv run pytest tests/ -v`
- [x] T030 Run linting: `uv run ruff check src/`
- [x] T031 Run formatting: `uv run ruff format --check src/`
- [x] T032 Update `src/calculator/__init__.py` to export `run_repl`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1 (Setup)**: No dependencies - can start immediately
- **Phase 2 (US1)**: Depends on Phase 1 - core REPL loop
- **Phase 3 (US2)**: Depends on Phase 2 - exit mechanisms
- **Phase 4 (US3)**: Depends on Phase 2 - help command
- **Phase 5 (Polish)**: Depends on all user stories

### Parallel Opportunities

- Phase 1: T002, T003 can run in parallel
- Phase 2: T004, T005, T006 can run in parallel
- Phase 3: T013, T014, T015 can run in parallel
- Phase 4: T021, T022 can run in parallel

---

## Implementation Strategy

### MVP First (User Story 1)

1. Complete Phase 1: Setup
2. Complete Phase 2: User Story 1
3. **STOP and VALIDATE**: `python -m main -i` works with multiple calculations
4. MVP ready for demo

### Full Implementation

1. Phase 1 → Phase 2 (MVP)
2. Phase 3 (exit commands)
3. Phase 4 (help)
4. Phase 5 (polish)

---

## Summary

| Metric | Count |
|--------|-------|
| Total Tasks | 32 |
| Setup Tasks | 3 |
| US1 Tasks | 9 |
| US2 Tasks | 8 |
| US3 Tasks | 5 |
| Polish Tasks | 7 |
| Parallel Opportunities | 12 tasks marked [P] |

**MVP Scope**: Phases 1-2 (12 tasks) delivers working interactive REPL

---

## Completion Status

**ALL 32 TASKS COMPLETED** - 2026-01-04

- 30/30 tests passing
- Linting: PASS
- Formatting: PASS
- Backward compatibility: VERIFIED
