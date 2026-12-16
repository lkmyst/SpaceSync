# SpaceSync - DevOps Approach and Development Workflow

**Project:** SpaceSync - Campus Discussion Room & Facility Booking System  
**Group:** Group 1  
**Prepared by:** TANXI  
**Role:** Project Leader / Coordinator

## 1. Development Methodology

The SpaceSync team has selected DevOps practices combined with
Agile Sprint planning to manage the software development process.

This approach allows the team to develop features incrementally,
review progress regularly and identify issues early.

For example, changes to facility availability may affect the
booking process. Continuous integration and testing can help
identify booking conflicts before deployment.

The main objectives are to:

- Improve collaboration between team members.
- Maintain consistent version control.
- Identify and resolve problems early.
- Support continuous integration and delivery.
- Ensure systematic project progress tracking.

## 2. DevOps Lifecycle

| Stage | Planned Activity |
|-------|------------------|
| Plan | Define project requirements and sprint objectives. |
| Code | Develop features using separate Git branches. |
| Build | Build the application and verify dependencies. |
| Test | Verify functionality and identify defects. |
| Release | Review and approve tested changes. |
| Deploy | Deploy the application to the target environment. |
| Operate | Maintain application functionality. |
| Monitor | Track system issues and collect feedback. |

## 3. Agile Sprint Planning

The project is divided into three planned sprints.
GitHub Milestones will be used to track sprint objectives.

### Sprint 1 - Project Planning and Initial Setup

- Define the project scope and objectives.
- Assign team responsibilities.
- Gather requirements and prepare user stories.
- Establish the DevOps workflow.
- Set up the GitHub repository.
- Prepare the initial system architecture and database design.

**Expected outcome:** A clear project plan and development
environment ready for implementation.

### Sprint 2 - Core Feature Development and Integration

- Review and integrate user authentication.
- Develop facility availability checking.
- Implement booking and cancellation functions.
- Prevent conflicting bookings.
- Integrate the application with the database.
- Establish CI/CD and automated testing.

**Expected outcome:** A functional booking system with
integrated core features.

### Sprint 3 - System Testing, Deployment and Final Delivery

- Conduct integration and functional testing.
- Identify and resolve defects.
- Review CI/CD results.
- Deploy the application.
- Finalise documentation and prepare the demonstration.

**Expected outcome:** A tested system ready for final
delivery and presentation.

## 4. Git Branching Strategy

The team will use separate branches to manage development
and protect the stability of the main branch.

| Branch | Purpose |
|--------|---------|
| main | Stable and reviewed project code |
| feat/* | New feature development |
| fix/* | Bug fixes |
| docs/* | Documentation updates |
| test/* | Testing-related changes |
| ci/* | CI/CD configuration changes |

### Proposed Contribution Workflow

1. Create a GitHub Issue for the assigned task.
2. Create a separate branch from the latest main branch.
3. Complete the assigned changes.
4. Commit changes using meaningful commit messages.
5. Push the branch to GitHub.
6. Create a Pull Request linked to the Issue.
7. Request a review from another team member.
8. Resolve review comments and failed checks.
9. Merge approved changes into the main branch.

## 5. Project Management and Kanban Workflow

GitHub Projects will be used to organise tasks and monitor
development progress.

| Status | Description |
|--------|-------------|
| Backlog | Tasks awaiting prioritisation. |
| Ready | Tasks with clear objectives and assigned owners. |
| In Progress | Tasks currently being worked on. |
| In Review | Tasks awaiting review and verification. |
| Done | Tasks completed and accepted. |

Team members should update their task status regularly.
The project leader will monitor progress, identify blockers
and coordinate tasks between team members.

## 6. Continuous Integration and Delivery

The team plans to introduce a CI/CD pipeline to support
automated builds and testing.

The proposed workflow is:

1. A team member pushes changes to a development branch.
2. Automated build and test checks are triggered.
3. The team reviews the results.
4. Failed checks are resolved before merging.
5. Approved changes are merged into the main branch.
6. A tested version is prepared for deployment.

For SpaceSync, an important verification scenario is ensuring
that two users cannot successfully reserve the same facility
for the same time slot.

## 7. Team Responsibilities

| Team Member | Responsibility |
|-------------|----------------|
| TANXI | Project coordination, DevOps workflow and sprint planning |
| WangHaowen | Requirements analysis and user stories |
| WANG TAO | Git repository and project documentation |
| JIN ZICHENG | System architecture and database design |
| LIUYUXIAO | CI/CD pipeline and software testing |

## 8. Sprint Review and Progress Monitoring

At the end of each sprint, the project leader will coordinate
a review meeting to:

- Evaluate completed tasks against sprint objectives.
- Identify incomplete tasks and development blockers.
- Review outstanding issues and pull requests.
- Collect feedback from team members.
- Adjust priorities for the next sprint.

An issue will be marked as completed once its expected
deliverables have been verified and any required changes
have been reviewed and accepted.

## 9. Project Tracking

- [Project Repository](https://github.com/lkmyst/SpaceSync)
- [GitHub Issues](https://github.com/lkmyst/SpaceSync/issues)
- [Sprint Milestones](https://github.com/lkmyst/SpaceSync/milestones)
- [DevOps Planning Issue #5](https://github.com/lkmyst/SpaceSync/issues/5)
