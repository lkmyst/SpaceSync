# CI/CD and Software Testing Plan

## 1. CI Pipeline

### 1.1 Workflow Configuration

The CI workflow is defined in `.github/workflows/ci.yml`. It runs on every
`push` and `pull_request`, uses `ubuntu-latest`, and requests read-only
repository permissions (`contents: read`). The `test-and-build` job, displayed
as **Test and build**, has a 10-minute timeout and runs these steps in order:

| Step                 | Action / command              | Purpose                                                               |
| -------------------- | ----------------------------- | --------------------------------------------------------------------- |
| Check out repository | `actions/checkout@v7`         | Retrieve the commit under test.                                       |
| Set up uv            | `astral-sh/setup-uv@v10.4.2`  | Install uv; `.python-version` selects Python 3.14.                    |
| Install dependencies | `uv sync --locked`            | Install the project and `dev` group from `uv.lock`, including pytest. |
| Run tests            | `uv run pytest -q`            | Execute the automated test suite.                                     |
| Build package        | `uv build`                    | Verify that source and wheel distributions can be produced.           |

`--locked` ensures that installation uses the recorded lockfile without
modifying it. The workflow uses the existing project dependencies and requires
no repository secrets. It is continuous integration only: it does not deploy,
publish or release the application.

### 1.2 Automated Tests

The current automated suite covers the initial project foundation:

- `tests/test_smoke.py` verifies that the installed `spacesync` package can be
  imported. It confirms the package environment is usable, but it does not
  verify any booking business rule.
- `tests/database/` verifies database engine creation, SQLite foreign-key
  enforcement and session-factory creation. Its fixtures use isolated
  temporary SQLite databases rather than developer data.

Business-rule tests will be added alongside the corresponding features. The
priority areas are listed in Section 3.

### 1.3 Verification and Quality Gate

The same checks can be run locally from the repository root:

```bash
uv sync --locked
uv run pytest -q
uv build
```

On GitHub, every push and pull request starts a fresh `Test and build` run. A
change should be merged only when the latest run passes and at least one other
team member has approved the pull request. Requiring this check through branch
protection is a repository administration setting.

A passing workflow confirms only the checks that are automated. It does not
replace code review or manual verification of behaviour that has no automated
test yet.

## 2. Testing Strategy

Testing follows the project's agreed stack and grows with the implementation:

- **Unit tests (pytest):** highest priority once business logic exists. Focus
  on small, isolated rules such as booking conflict detection, time-slot
  validation and status transitions. Keep these tests fast, deterministic and
  independent of the network.
- **Model and database tests (pytest with SQLite/SQLAlchemy):** extend the
  existing `tests/database/` suite to cover model mappings, enums,
  relationships and integrity constraints. Each test should use its own
  isolated temporary or in-memory SQLite database.
- **Integration and API tests (Flask test client):** verify that routes enforce
  authentication, authorization and business rules end to end, and that only
  one of two competing booking requests can succeed.
- **Manual UI verification:** frontend checks are performed manually in a
  modern browser because the agreed frontend stack uses plain HTML, CSS and
  JavaScript without a test framework. Adding browser automation or other new
  test dependencies requires team agreement first.

Time-dependent tests should use fixed reference times or a controlled clock so
that their outcome does not depend on when the suite is executed. Test names
and assertions should describe the rule being verified. Every reported defect
should have a reproducible regression test whenever practical.

## 3. Priority Test Scenarios

The following cases translate the [Requirements Specification](requirements.md),
[Product Backlog](product-backlog.md) and [Database Design](database-design.md)
into an initial test-case baseline. They will be refined when the interfaces
are implemented.

| Priority | Area                   | Scenarios to verify                                                                                                                                                                                                         |
| -------- | ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| P0       | Double-booking rules   | A new booking is rejected when it overlaps a `Pending` or `Approved` booking for the same facility. Back-to-back bookings such as 09:00-10:00 and 10:00-11:00 are allowed. A different facility is not blocked. `Rejected`, `Cancelled` and `Completed` records do not occupy a slot. |
| P0       | Booking time rules     | Start and end must be on the hour or half-hour; start must be earlier than end; requests must be submitted at least one hour before start; all booking times use Malaysia time (UTC+8).                                      |
| P0       | Initial booking status | A facility with `need_review = True` creates a `Pending` booking with no reviewer. A facility with `need_review = False` creates an `Approved` booking and records the System account and review timestamp. Initial status must come from the backend, not client input. |
| P0       | Admin authorization    | Only an administrator can approve or reject a request. Other users must be denied where the rules require it.                                                                                                               |
| P0       | Ownership and privacy  | A regular user can view and cancel only their own bookings. Accessing or modifying another user's booking through regular user access must be denied.                                                                        |
| P1       | Approval lifecycle     | Only `Pending` requests can be approved or rejected. Approved requests occupy their slot; rejected requests release it. Review information is recorded for the corresponding transition.                                      |
| P1       | Cancellation           | An owner can cancel their own `Pending` or `Approved` booking at least one hour before start. An administrator can cancel any user's booking at any time. Cancelled bookings no longer block others.                         |
| P1       | Terminal states        | `Rejected`, `Cancelled` and `Completed` bookings cannot be restored or resubmitted; a new booking record is required. An approved booking becomes `Completed` when its end time is reached without overwriting earlier review information. |
| P1       | Concurrent booking     | Two concurrent requests for the same facility and overlapping slot must not both succeed. Final verification requires the real API and database transaction logic.                                                            |
| P1       | Authentication         | User-specific features and booking operations require authentication; the local database simulates SSO; a System account cannot authenticate as an ordinary user.                                                            |
| P2       | Database integrity     | `login_id` uniqueness, required fields, valid enum values, valid relationships and the documented user-role rules hold. A booking cannot belong to a System account, and a Student cannot be an administrator.                |

The conflict rule is an overlap test on half-open intervals: bookings A and B
conflict when `A.start_time < B.end_time` and `B.start_time < A.end_time`.
Boundary tests should explicitly cover equal start times, equal end times,
partial overlap, one interval fully inside another and zero-length intervals.

## 4. Planned Work

| Area                               | Planned testing and automation work                                                                                                                                               |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Database models and constraints    | Extend `tests/database/` with model, enum, relationship and constraint tests. Assert only rules that have been agreed in the database design.                                     |
| Availability and booking logic     | Add unit tests for slot validation, overlap detection, initial status assignment and status transitions. Add Flask API tests for create, cancel, approve and reject flows.         |
| Concurrency and integration        | Verify competing requests against the real API and database transaction logic, including the rule that only one overlapping booking can succeed.                                 |
| Continuous quality                 | Review tests in every feature pull request, keep the `Test and build` check required before merge, and retain a regression test for each fixed defect.                          |
| Coverage reporting and UI automation | Evaluate only after core tests exist. Adding coverage or browser-testing dependencies requires team agreement; no such dependency is configured now.                             |
| Delivery                           | Add artifact retention or automated deployment only after a runnable application, hosting target and release process are agreed. The current workflow is CI only.               |

## 5. Dependencies and Open Questions

- Business-rule testing depends on the availability, booking, approval and
  authentication implementations. Existing tests cover foundation behaviour
  only.
- The following design decisions remain open and should be clarified before
  tests treat them as final rules: the exact statuses an administrator may
  cancel, developer privileges, detailed database constraints and the final
  deployment environment.
- Automated checks depend on a clean GitHub-hosted runner and the committed
  lockfile. Test results should be checked on the latest workflow run rather
  than assumed from an earlier commit.

## 6. References

- [DevOps Approach and Development Workflow](devops-workflow.md)
- [Requirements Specification](requirements.md)
- [Product Backlog](product-backlog.md)
- [System Architecture](architecture.md)
- [Database Design](database-design.md)
- [Contributing Guide](../CONTRIBUTING.md)
- [SpaceSync repository](https://github.com/lkmyst/SpaceSync)
