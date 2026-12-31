# CI/CD and Software Testing Plan

## 1. CI Pipeline

### 1.1 Pipeline Steps

The CI workflow is defined in `.github/workflows/ci.yml` and runs on every
`push` and `pull_request`.

The workflow uses `uv` to install project dependencies, execute automated tests
and verify package builds:

| Command            | Purpose                                                        |
| ------------------ | -------------------------------------------------------------- |
| `uv sync --locked` | Install the project and development dependencies from uv.lock. |
| `uv run pytest -q` | Execute the automated test suite.                              |
| `uv build`         | Verify that source and wheel distributions can be produced.    |

The `--locked` option ensures that dependency installation does not modify the
committed lockfile.

The workflow provides continuous integration only. It does not deploy, publish
or release the application.

### 1.2 Automated Tests

The automated suite currently covers the project foundation and authentication
functionality:

- `tests/test_smoke.py` verifies that the installed `spacesync` package can be
  imported. It confirms the package environment is usable, but it does not
  verify any booking business rule.
- `tests/database/` verifies database engine creation, SQLite foreign-key
  enforcement and session-factory creation. Its fixtures use isolated
  temporary SQLite databases rather than developer data.
- `tests/authentication/` verifies login and logout functionality, including
  successful authentication, invalid credentials, account restrictions and
  session handling.

Automated tests are developed alongside their corresponding features. Further
coverage will be added as additional functionality is implemented.

### 1.3 Verification and Quality Gate

The same checks can be run locally from the repository root:

```bash
uv sync --locked
uv run pytest -q
uv build
```

On GitHub, every push and pull request starts a fresh `Test and build` run. The
repository ruleset requires this check to pass before merging and requires at
least one other team member to approve the pull request.

A passing workflow confirms only the checks that are automated. It does not
replace code review or manual verification of behaviour that has no automated
test yet.

## 2. Testing Strategy

Testing is performed at different levels as the application develops. The
strategy focuses on verifying individual business logic, interactions
between system components and user-facing behaviour.

### 2.1 Unit Testing

Unit tests verify individual functions and business rules in isolation. They
focus on logic that can be tested without running the full application.

Key areas include:

- Booking time-slot validation.
- Booking conflict detection.
- Initial booking status assignment.
- Booking status transitions.
- Role and permission checks.

### 2.2 Integration Testing

Integration testing is used to verify that multiple system components work
together correctly.

Key areas include:

- SQLAlchemy model mappings, relationships and database constraints.
- Database operations and transaction behaviour.
- Flask routes and API responses using the Flask test client.
- Authentication and authorization across API endpoints.
- Booking creation, approval, rejection and cancellation workflows.
- Concurrent booking requests to verify that overlapping bookings cannot both
  succeed.

### 2.3 Manual Testing

Manual testing is used to verify frontend behaviour and complete user workflows
through modern web browsers.

Key areas include:

- Page rendering and layout.
- Form validation and user feedback.
- Navigation and interaction between frontend components.
- End-to-end booking workflows from the user's perspective.

Browser automation is not currently configured. Introducing automated UI testing
tools or additional dependencies requires team agreement.

### 2.4 General Testing Principles

- Tests should be deterministic and independent of external services wherever
  practical.
- Time-dependent tests should use fixed reference times or a controlled clock.
- Test names and assertions should clearly describe the behaviour that is being
  verified.
- Every reported defect should have a reproducible regression test whenever
  practical.

## 3. Priority Test Scenarios

Test priorities are determined by their impact on core system functionality,
data integrity and user operations. The following areas establish an initial
baseline derived from existing documents, including `docs/requirements.md`,
`docs/architecture.md` and `docs/database-design.md`.

| Priority | Test Area                                | Verification Focus                                                                                                                                                                   |
| -------- | ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| P0       | Booking validation and availability      | Verify booking time validation, submission constraints and conflict detection. Ensure that overlapping bookings cannot be created for the same facility.                             |
| P0       | Authentication and authorization         | Verify user authentication, role-based permissions, booking ownership and access restrictions. Ensure that System accounts cannot authenticate as ordinary users.                    |
| P0       | Booking creation and approval            | Verify that bookings receive the correct initial status based on facility approval requirements. Ensure that automatic approval and reviewer information are handled by the backend. |
| P1       | Booking lifecycle and cancellation       | Verify permitted status transitions, cancellation rules, terminal states and automatic completion. Ensure that existing review information is preserved where required.              |
| P1       | API and component integration            | Verify that frontend requests, Flask routes, application logic and database operations work together correctly, including appropriate responses to failed operations.                |
| P1       | Database integrity                       | Verify entity relationships, required fields, uniqueness, valid status values and user-role constraints.                                                                             |
| P1       | Concurrent booking requests              | Verify that simultaneous requests for overlapping time slots cannot both succeed.                                                                                                    |
| P2       | User interface and workflow verification | Verify complete user workflows, frontend interactions, form validation and appropriate feedback through a browser.                                                                   |

Priority definitions:

- P0 – Critical: Core functionality and security requirements that must be
  verified before the corresponding features are considered complete.
- P1 – High: Important integration, lifecycle and data integrity requirements
  that must be verified as the application develops.
- P2 – Normal: Additional user-facing and usability requirements that
  complement core functionality testing.

These priorities provide an initial testing baseline. Specific test cases will
be developed alongside their corresponding features and refined as future
implementation progresses.

## 4. Dependencies and Open Questions

- Remaining business-rule testing depends on the facility availability, booking
  and approval implementations.
- The following design decisions remain open and should be clarified before
  corresponding tests are finalized:
  - Developer privileges
  - Final deployment environment

## 5. References

- [DevOps Approach and Development Workflow](devops-workflow.md)
- [Requirements Specification](requirements.md)
- [System Architecture](architecture.md)
- [Database Design](database-design.md)
