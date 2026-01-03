# Feature Specification: CLI Basic Calculator

**Feature Branch**: `001-cli-calculator`
**Created**: 2026-01-04
**Status**: Draft
**Input**: User description: "Build a basic CLI calculator that handles addition, subtraction, multiplication, and division with challenges: decimal handling, zero division handling, negative numbers handling, invalid input handling"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Perform Basic Arithmetic (Priority: P1)

As a user, I want to enter two numbers and an operation so that I can get the correct result for addition, subtraction, multiplication, or division.

**Why this priority**: This is the core functionality of the calculator. Without basic arithmetic, the product has no value.

**Independent Test**: Can be fully tested by entering various number pairs with each operation and verifying correct results.

**Acceptance Scenarios**:

1. **Given** the calculator is running, **When** user enters `5 + 3`, **Then** the result `8` is displayed
2. **Given** the calculator is running, **When** user enters `10 - 4`, **Then** the result `6` is displayed
3. **Given** the calculator is running, **When** user enters `7 * 6`, **Then** the result `42` is displayed
4. **Given** the calculator is running, **When** user enters `20 / 4`, **Then** the result `5` is displayed

---

### User Story 2 - Handle Decimal Numbers (Priority: P2)

As a user, I want to perform calculations with decimal numbers so that I can work with precise values.

**Why this priority**: Real-world calculations frequently involve decimals; this extends the core functionality to practical use cases.

**Independent Test**: Can be fully tested by entering decimal numbers and verifying accurate results.

**Acceptance Scenarios**:

1. **Given** the calculator is running, **When** user enters `3.5 + 2.5`, **Then** the result `6.0` is displayed
2. **Given** the calculator is running, **When** user enters `10.5 / 2`, **Then** the result `5.25` is displayed
3. **Given** the calculator is running, **When** user enters `0.1 + 0.2`, **Then** the result `0.3` is displayed (precision matters)

---

### User Story 3 - Handle Negative Numbers (Priority: P3)

As a user, I want to perform calculations with negative numbers so that I can handle a full range of values.

**Why this priority**: Negative number support extends usability without being critical to basic operation.

**Independent Test**: Can be fully tested by entering negative numbers and verifying correct handling.

**Acceptance Scenarios**:

1. **Given** the calculator is running, **When** user enters `-5 + 3`, **Then** the result `-2` is displayed
2. **Given** the calculator is running, **When** user enters `-10 * -2`, **Then** the result `20` is displayed
3. **Given** the calculator is running, **When** user enters `5 - -3`, **Then** the result `8` is displayed

---

### User Story 4 - Handle Errors Gracefully (Priority: P4)

As a user, I want clear error messages when I make mistakes so that I understand what went wrong and can correct my input.

**Why this priority**: Error handling improves user experience but the calculator remains functional without it.

**Independent Test**: Can be fully tested by entering invalid inputs and verifying appropriate error messages.

**Acceptance Scenarios**:

1. **Given** the calculator is running, **When** user enters `10 / 0`, **Then** an error message "Cannot divide by zero" is displayed
2. **Given** the calculator is running, **When** user enters `abc + 5`, **Then** an error message indicating invalid input is displayed
3. **Given** the calculator is running, **When** user enters an unsupported operation like `5 ^ 2`, **Then** an error message "Unsupported operation" is displayed

---

### Edge Cases

- What happens when user enters extremely large numbers? System handles within standard numeric limits and displays overflow error if exceeded
- How does system handle whitespace in input? Whitespace around operators and numbers is tolerated
- What happens when user enters empty input? Error message prompts for valid input
- How does system handle trailing zeros in decimals? Display normalized result (e.g., `6` not `6.00000`)

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST perform addition of two numbers and display the sum
- **FR-002**: System MUST perform subtraction of two numbers and display the difference
- **FR-003**: System MUST perform multiplication of two numbers and display the product
- **FR-004**: System MUST perform division of two numbers and display the quotient
- **FR-005**: System MUST accept decimal numbers (e.g., 3.14, 0.5, -2.7)
- **FR-006**: System MUST accept negative numbers (e.g., -5, -3.14)
- **FR-007**: System MUST display "Cannot divide by zero" error when division by zero is attempted
- **FR-008**: System MUST display "Invalid input" error when non-numeric values are entered
- **FR-009**: System MUST display "Unsupported operation" error for operations other than +, -, *, /
- **FR-010**: System MUST accept input from command line interface
- **FR-011**: System MUST display results to standard output
- **FR-012**: System MUST handle precision for decimal operations (avoid floating-point errors like 0.1 + 0.2 = 0.30000000000000004)

### Key Entities

- **Operand**: A numeric value (integer or decimal, positive or negative) that participates in a calculation
- **Operator**: A symbol (+, -, *, /) representing the arithmetic operation to perform
- **Result**: The numeric outcome of applying an operator to two operands
- **Error**: A descriptive message explaining why a calculation could not be completed

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can complete any valid calculation in under 1 second from input to result display
- **SC-002**: 100% of valid arithmetic expressions produce mathematically correct results
- **SC-003**: 100% of error conditions display a user-readable error message (no raw exceptions)
- **SC-004**: Decimal calculations produce accurate results (0.1 + 0.2 equals exactly 0.3)
- **SC-005**: Users can understand and correct errors within one retry attempt based on error messages

## Assumptions

- Input format is `<number> <operator> <number>` (e.g., `5 + 3`)
- The calculator operates on exactly two operands per calculation (no chained operations like `5 + 3 - 2`)
- The calculator runs as a single-execution CLI tool (not an interactive REPL loop)
- Standard numeric limits apply (within Python's float/decimal range)
