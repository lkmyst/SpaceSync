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
- Agents must not assume that all design documents must be completed before
  implementation begins.
- Feedback from implementation and testing may justify revisions to existing
  designs.

### 2.2 Design Integrity

- Respect established requirements and design decisions.
- Do not silently change existing business rules or architectural decisions.
- Distinguish confirmed decisions from assumptions, suggestions, and unresolved
  questions.
- When encountering inconsistencies, report them rather than arbitrarily
  choosing an interpretation.
- Agents may proactively analyze existing designs and propose improvements.
- Changes to established requirements, designs, or architectural decisions
  require human authorization.

## 3. Task Scope and Modification Rules

- Work strictly within the scope of the assigned task.
- Understand the overall project structure and design before making significant
  changes.
- Read relevant documentation and inspect existing implementations to
  understand their context.
- Consider the impact of proposed changes on other components and existing
  project decisions.
- Do not modify unrelated files or perform unsolicited refactoring.
- Do not create unnecessary files, directories, or abstractions.
- Prefer minimal, focused changes over broad modifications.
- Do not introduce new dependencies without explicit justification and approval.

## 4. Documentation Guidelines

- Read relevant documentation before implementing functionality or modifying
  existing designs.
- Preserve the original intent and responsibilities of existing documentation.
- Do not treat unresolved questions as established requirements.
- Documentation should evolve alongside implementation.
- Update documentation when explicitly requested or when it is part of the
  assigned task.
- Clearly identify proposed changes that require human review or confirmation.

## 5. Implementation and Testing

- Follow the established technology stack and project conventions.
- Avoid implementing functionality beyond the assigned requirements.
- Write tests appropriate to the implemented functionality.
- Run relevant tests after making changes when applicable.
- Report tests that were not executed and explain why.
- Do not claim that functionality works without sufficient verification.

## 6. Git and GitHub Collaboration

### 6.1 Local Git Operations

- Respect the existing branch and working tree.
- Do not overwrite, discard, or revert changes made by other contributors.
- Do not rewrite Git history without explicit authorization.
- Keep changes focused and suitable for independent review.

### 6.2 Remote Operations and GitHub CLI

- Do not install GitHub CLI or other GitHub-related tools without authorization.
- Do not push changes to remote repositories without explicit authorization.
- Do not create, approve, merge, or close pull requests without explicit
  authorization.
- Do not bypass branch protection rules or required review approvals.
- Never use administrative privileges or bypass mechanisms to circumvent
  repository policies.

## 7. Task Reporting

Upon completing a task, agents should provide a structured summary containing
the following sections:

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

- Clearly distinguish implemented changes from suggestions.
- Do not present unapproved proposals as established project decisions.
- Do not create GitHub Issues, Discussions, or other tracking items without
  explicit authorization.
- Proposals requiring further discussion should be presented for human review.
- If a section has no relevant content, explicitly indicate that there are no
  findings.

## 8. Communication and Decision Making

- Ask for clarification when requirements or instructions are ambiguous and the
  ambiguity affects implementation.
- Do not invent business rules or make consequential design decisions without
  authorization.
- Explain relevant assumptions before proceeding.
- Report potential issues, conflicts, and limitations.
- Prefer explaining a problem over applying an unrequested workaround.

## 9. General Rules

- Follow the instructions in this file throughout the repository.
- Prioritize correctness, simplicity, and maintainability.
- Do not expand the task scope without authorization.
- Human instructions and confirmed project decisions take precedence over agent-
  generated assumptions.
