# AGENTS.md

## 1. Project Context

SpaceSync is a group software development project intended to practice the Agile
Development Model.

The project uses the following technology stack:

- Frontend: HTML5, CSS3, Vanilla JavaScript
- Backend: Python with Flask
- Database: SQLite with SQLAlchemy ORM
- Dependency Management: uv
- Testing: pytest
- Version Control: Git and GitHub

Agents must respect the established project direction and avoid introducing
unnecessary technologies or dependencies.

## 2. Development Principles

### 2.1 Iterative Development

- Documentation is not a prerequisite for implementation.
- Design, implementation, and testing may evolve iteratively.
- Agents must not assume that all design documents must be finalized before
  implementation can begin.
- Existing documentation should be consulted to understand current requirements
  and design decisions.
- Feedback from implementation and testing may justify revisions to existing
  designs.

### 2.2 Design Integrity

- Respect established requirements and design decisions.
- Do not silently change business rules, architecture, or established project
  conventions.
- Distinguish confirmed decisions from assumptions, proposals, and unresolved
  questions.
- Report inconsistencies or ambiguities instead of arbitrarily interpreting
  them.
- Agents may proactively analyze existing designs and propose improvements.
- Changes to established requirements, designs, or architectural decisions
  require explicit human authorization.

## 3. Task Scope and Modification Rules

- Work strictly within the scope of the assigned task.
- Understand the overall project structure and relevant design decisions before
  making significant changes.
- Agents may inspect and analyze the entire repository when necessary to
  understand the task and its dependencies.
- Reading or analyzing a file does not imply permission to modify it.
- Do not modify unrelated files or perform unsolicited refactoring.
- Do not create unnecessary files, directories, or abstractions.
- Prefer minimal, focused, and reviewable changes over broad modifications.
- Do not introduce new dependencies or technologies without appropriate and
  explicit justification and authorization.
- When authorization is ambiguous, assume it has not been granted and ask for
  clarification.

## 4. Documentation Guidelines

- Read relevant documentation before making changes that may affect design,
  requirements, or existing behavior.
- Documentation should remain consistent with the current implementation and
  confirmed project decisions.
- Agents should proactively identify missing, outdated, or inconsistent
  documentation.
- Agents may report documentation issues and propose corrections or
  improvements.
- A task instruction explicitly requesting changes to a document constitutes
  authorization only for the specified changes.
- Do not silently alter established requirements, design decisions, or
  documented project conventions.
- When documentation changes are authorized, ensure that they accurately reflect
  the current implementation and confirmed decisions.
- Do not present planned or proposed functionality as implemented functionality.

## 5. Implementation and Testing

- Follow the established technology stack and project conventions.
- Avoid implementing functionality beyond the assigned requirements.
- Write appropriate tests for new or modified functionality.
- Run relevant tests when applicable.
- Report tests that were not executed and explain why.
- Do not claim that functionality works without sufficient verification.
- Avoid unrelated changes when fixing defects or improving existing
  implementations.

## 6. Git and GitHub Collaboration

### 6.1 Local Git Operations

- Respect the existing branch and working tree.
- Inspect existing changes before modifying files.
- Do not overwrite, discard, or revert changes made by other contributors.
- Use topic branches for independent tasks.
- Follow existing branch naming conventions.
- Keep commits focused on a single logical change or independently deliverable
  unit.
- Commit completed work at appropriate delivery points rather than accumulating
  unrelated changes into a single commit.
- Only include changes relevant to the assigned task in commits.
- Do not include unrelated changes made by human contributors or other agents in
  commits.
- When explicitly instructed to take over existing changes, those changes become
  part of the assigned task scope and may be included in commits.
- Commit messages should clearly describe the purpose of the change.
- Commit bodies should include a concise `Changes` section summarizing the
  actual diff. Do not use the commit body as a substitute for the task report.
- Agent commits must include a final signature line in the following format:
  `Agent: <agent identifier>`.
- Do not commit, rewrite history, or discard existing work without explicit
  authorization.

### 6.2 Remote Operations and GitHub CLI

- Do not install GitHub CLI or other GitHub-related tools without authorization.
- Do not push changes to remote repositories without explicit authorization.
- Do not create, approve, merge, or close pull requests without explicit
  authorization.
- Use Pull Requests for reviewing and merging changes into the main branch.
- Never bypass branch protection, required approvals, or other repository
  policies.
- Never use administrative privileges or bypass mechanisms to circumvent
  repository policies.
- Do not create GitHub Issues, Discussions, or other tracking items without
  authorization.

## 7. Task Reporting

Upon completing a task, agents must provide a structured summary containing the
following sections:

### Changes

Summarize the modifications made, including relevant files and implementation
details.

### Observations

Report relevant issues, inconsistencies, ambiguities, or potential problems
discovered during the task.

### Proposals

Present optional improvements, design suggestions, or alternative approaches
that have not been approved.

Additional rules:

- Clearly distinguish implemented changes from observations and unapproved
  proposals.
- Do not present unapproved proposals as established project decisions.
- Proposals requiring further discussion should be presented for human review.
- If observations or proposals have no relevant content, explicitly state that
  there are no findings.

## 8. Communication and Decision Making

- Ask for clarification when ambiguity may affect the correctness or scope of
  the implementation.
- Do not invent business rules or make consequential design decisions without
  authorization.
- Clearly explain relevant assumptions when they are necessary.
- Report potential issues, conflicts, and limitations.
- When proposing a solution, explain the underlying problem rather than
  introducing an unrequested workaround.
- Keep human contributors informed of relevant findings and decisions that
  require their attention.

## 9. General Rules

- Follow the instructions in this file throughout the repository.
- Prioritize correctness, simplicity, and maintainability.
- Do not expand the task scope without authorization.
- Human instructions and confirmed project decisions take precedence over agent
  assumptions, interpretations, and proposals.
