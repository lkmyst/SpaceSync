# Contributing to SpaceSync

This document describes the basic guidelines for contributing to SpaceSync.

## Development Environment

SpaceSync is a web-based campus facility booking system. Before contributing,
make sure you have:

- Python 3.14.
- uv for managing the Python environment and dependencies.
- Git.

The frontend uses HTML5, CSS3, and Vanilla JavaScript with no build tooling, so
a modern web browser is sufficient for manual verification.

Install the project dependencies from the repository root:

```bash
uv sync
```

## Architecture

SpaceSync consists of:

- **Frontend:** HTML5, CSS3, and Vanilla JavaScript.
- **Backend:** Python with Flask, exposing a RESTful JSON API over HTTP.
- **Database:** SQLite accessed through SQLAlchemy.
- **Testing:** pytest.

## Development Workflow

1. Create or claim a GitHub Issue for the task.
2. Create a branch from the latest `main`, following the agreed branch naming:
   - `feat/*` for new features
   - `fix/*` for bug fixes
   - `docs/*` for documentation updates
   - `test/*` for testing-related changes
   - `ci/*` for CI/CD configuration changes
3. Implement your changes.
4. Run the relevant tests.
5. Commit your changes using descriptive commit messages.
6. Push the branch and open a Pull Request linked to the Issue.
7. Request a review from another team member, and resolve review comments and
   failed checks.
8. Merge approved changes into `main`.

Do not commit directly to `main`.

## Code Style

- Follow the project's confirmed design decisions and conventions.
- Use Python and Flask for backend code, and HTML5, CSS3, and Vanilla
  JavaScript for frontend code.
- Manage dependencies with uv and `pyproject.toml`; avoid unnecessary
  dependencies or introducing new technologies without agreement.
- Use SQLAlchemy for database access.
- Write tests with pytest.
- Keep implementations simple and readable.
- Add or update tests when modifying existing functionality.
- Keep changes focused on a single purpose.

## Testing

Use uv to run the test suite:

```bash
uv run pytest
```

Run the tests relevant to your change before opening a Pull Request. Only claim
functionality works when it has been verified.

## Commit Messages

Use descriptive commit messages.

The following prefixes are recommended:

- `feat`: New functionality.
- `fix`: Bug fixes.
- `refactor`: Code restructuring.
- `test`: Test-related changes.
- `docs`: Documentation changes.
- `build`: Build and dependency changes.
- `ci`: CI/CD configuration changes.

Examples:

- `feat: add booking conflict detection`
- `fix: correct facility availability check`
- `docs(architecture): update technology stack`

## Pull Requests

Before submitting a Pull Request:

- Ensure the relevant tests pass.
- Update documentation when requirements, design, or behavior change.
- Provide a clear description of your changes.
- Link the Pull Request to the related Issue.
- Keep changes focused on a single purpose.

All Pull Requests should be reviewed before merging into `main`.
