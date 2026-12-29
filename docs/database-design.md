# Database Design

## 1. Overview

This document describes the baseline database design for SpaceSync. It defines
the core entities, their attributes, relationships, and the business rules
governing booking records.

The database currently consists of three core entities:

- **User**: Stores user identity and authentication information.
- **Facility**: Stores information about bookable facilities.
- **Booking**: Stores booking requests and their lifecycle information.

## 2. Design Principles

The database design follows these principles:

- Use surrogate primary keys to identify records.
- Use foreign keys to represent relationships between entities.
- Preserve booking records instead of physically deleting them.
- Represent booking lifecycle changes through status transitions.
- Keep the latest review information in the Booking entity.
- Use a dedicated system account to represent automated operations.
- Avoid introducing additional entities or attributes without a demonstrated
  business requirement.

## 3. Entities

### 3.1 User

The User entity stores information about individuals and system accounts
interacting with SpaceSync.

| Attribute       | Data Type      | Key Constraints | Nullable             | Description                              |
| --------------- | -------------- | --------------- | -------------------- | ---------------------------------------- |
| `user_id`       | Integer        | Primary Key     | No                   | Internal user identifier                 |
| `login_id`      | String(50)     | UNIQUE          | No                   | School login identifier                  |
| `password_hash` | String(255)    |                 | No (except `System`) | Hashed password for local authentication |
| `display_name`  | String(50)     |                 | No                   | User's display name                      |
| `user_type`     | Enum(UserType) |                 | No                   | Type of user                             |
| `is_admin`      | Boolean        |                 | No                   | Indicates administrator privileges       |

#### User Types

SpaceSync defines three user types:

| User Type | Description                |
| --------- | -------------------------- |
| `Student` | A student account          |
| `Staff`   | A staff account            |
| `System`  | A dedicated system account |

The `is_admin` attribute determines whether a Staff account has administrator
privileges.

The following combinations are valid:

| User Type | `is_admin` | Description     |
| --------- | ---------- | --------------- |
| Student   | False      | Regular student |
| Staff     | False      | Regular staff   |
| Staff     | True       | Administrator   |
| System    | False      | System account  |

The following rules apply:

- A Student cannot be an administrator.
- A System account cannot have administrator privileges.
- A System account cannot be used for ordinary user authentication.
- A System account cannot be the owner of a Booking.
- A System account must not be deleted through ordinary administrative
  operations.
- A System account always has `user_id = 0` and `login_id = 'system'`.
- The `password_hash` of a System account must be `NULL`.

#### System Account

SpaceSync uses a dedicated System account to represent automated approval
operations.

This allows automated and manual approvals to use the same `reviewed_by`
attribute in the Booking entity.

The System account is a special account rather than a regular Student or Staff
account.

#### Authentication

The current implementation uses local database authentication to simulate the
school's SSO mechanism.

The `login_id` attribute represents the user's school login identifier. The
`password_hash` attribute stores the locally managed password hash.

The authentication mechanism may be replaced or adapted if actual SSO
integration is introduced in the future.

### 3.2 Facility

The Facility entity stores information about resources available for booking.

| Attribute       | Data Type  | Key Constraints | Nullable | Description                                          |
| --------------- | ---------- | --------------- | -------- | ---------------------------------------------------- |
| `facility_id`   | Integer    | Primary Key     | No       | Internal facility identifier                         |
| `facility_name` | String(50) |                 | No       | Facility name                                        |
| `need_review`   | Boolean    |                 | No       | Indicates whether administrator approval is required |

#### Review Requirement

The `need_review` attribute determines the approval behavior of bookings created
for a facility.

| `need_review` | Initial Booking Status | Approval Method               |
| ------------- | ---------------------- | ----------------------------- |
| True          | `Pending`              | Manual administrator approval |
| False         | `Approved`             | Automatic system approval     |

The following rules apply:

- When `need_review` is True, a newly submitted booking enters the `Pending`
  state and requires administrator approval.
- When `need_review` is False, a newly submitted booking is automatically
  approved.
- Automatically approved bookings must record the System account as the
  reviewer.

The initial booking status must be determined by the backend according to the
facility's `need_review` value. It must not be trusted as user-submitted input
from the frontend.

This design separates facility classification from approval behavior. The
database only stores whether a facility requires manual review, without encoding
facility categories or hardcoding category-to-approval mappings.

### 3.3 Booking

The Booking entity stores booking requests and their current lifecycle
information.

| Attribute     | Data Type        | Key Constraints         | Nullable | Description                                              |
| ------------- | ---------------- | ----------------------- | -------- | -------------------------------------------------------- |
| `booking_id`  | Integer          | Primary Key             | No       | Internal booking identifier                              |
| `user_id`     | Integer          | Foreign Key -> User     | No       | User who created the booking                             |
| `facility_id` | Integer          | Foreign Key -> Facility | No       | Facility being booked                                    |
| `start_time`  | DateTime         |                         | No       | Booking start time                                       |
| `end_time`    | DateTime         |                         | No       | Booking end time                                         |
| `created_at`  | DateTime         |                         | No       | Booking submission time                                  |
| `status`      | Enum(StatusType) |                         | No       | Current booking status                                   |
| `reviewed_by` | Integer          | Foreign Key -> User     | Yes      | User or system account responsible for the latest review |
| `reviewed_at` | DateTime         |                         | Yes      | Timestamp of the latest review                           |

Each Booking belongs to exactly one User and one Facility.

A User may create multiple bookings, and a Facility may have multiple booking
records.

#### Review Information

The `reviewed_by` and `reviewed_at` attributes represent the latest review
operation on a booking.

They are nullable because a newly submitted booking may still be awaiting
approval.

| Scenario               | `reviewed_by`     | `reviewed_at`      |
| ---------------------- | ----------------- | ------------------ |
| Pending                | NULL              | NULL               |
| Manually approved      | Administrator ID  | Review timestamp   |
| Manually rejected      | Administrator ID  | Review timestamp   |
| Automatically approved | System account ID | Approval timestamp |

Cancellation does not overwrite the previous review information.

These attributes are not intended to maintain a complete history of booking
operations.

A separate `BookingLog` entity may be introduced in the future if detailed
operation history becomes necessary.

## 4. Booking Lifecycle

### 4.1 Booking Statuses

SpaceSync defines five booking statuses:

| Status      | Description                       | Occupies Facility |
| ----------- | --------------------------------- | ----------------- |
| `Pending`   | Awaiting administrator approval   | Yes               |
| `Approved`  | Booking has been approved         | Yes               |
| `Rejected`  | Booking request has been rejected | No                |
| `Cancelled` | Booking has been cancelled        | No                |
| `Completed` | Booking period has ended normally | No                |

The `Completed` status distinguishes bookings that have concluded normally from
those that were rejected or cancelled.

### 4.2 Initial Status Assignment

The initial status is determined by the facility's `need_review` value.

- `need_review` = True: The booking is created as `Pending`.
- `need_review` = False: The booking is automatically created as `Approved`.

For automatically approved bookings, the System account is recorded in
`reviewed_by`, and the approval timestamp is recorded in `reviewed_at`.

### 4.3 Status Transitions

The currently supported transitions are:

| Current Status | Target Status | Trigger                        |
| -------------- | ------------- | ------------------------------ |
| New            | Pending       | Booking submitted for approval |
| New            | Approved      | Automatically approved booking |
| Pending        | Approved      | Administrator approves         |
| Pending        | Rejected      | Administrator rejects          |
| Pending        | Cancelled     | Owner or administrator cancels |
| Approved       | Cancelled     | Owner or administrator cancels |
| Approved       | Completed     | Booking period ends            |

`Rejected`, `Cancelled`, and `Completed` are terminal states.

A booking in a terminal state cannot be restored or resubmitted.
A new booking record must be created if another booking is needed.

### 4.4 Automatic Completion

An Approved booking is automatically transitioned to `Completed` when its
`end_time` is reached.

This transition is handled by the system rather than requiring manual
administrator confirmation.

The current design assumes that the scheduled booking period ending is
sufficient to mark the booking as Completed.

This status does not imply that the system has verified the user's actual
attendance or facility usage.

## 5. Booking Rules

### 5.1 Booking Time Rules

The following rules apply to booking submissions:

- A booking must be submitted at least one hour in advance.
- Booking start and end times must use whole-hour or half-hour increments.
- The start time must be earlier than the end time.
- Booking times cannot be modified after submission.
- All booking times use Malaysia local time (UTC+8).

### 5.2 Booking Conflicts

Pending and Approved bookings are considered occupied time slots.

Rejected, Cancelled, and Completed bookings do not occupy facility availability.

Two bookings for the same facility conflict when their time intervals overlap.

For bookings A and B, a conflict exists when:

```text
A.start_time < B.end_time
AND
B.start_time < A.end_time
```

This uses a half-open interval interpretation. Therefore, two consecutive
bookings are allowed when the end time of one booking equals the start time of
another.

For example:

```text
Booking A: 09:00 - 10:00
Booking B: 10:00 - 11:00
```

These bookings do not conflict.

The backend must validate booking availability when creating a booking, even if
the frontend has already checked availability.

This prevents conflicting bookings from being created through concurrent
requests.

### 5.3 Booking Cancellation

Users may cancel their own bookings in `Pending` or `Approved` status.

Administrators may cancel bookings belonging to any user without the ordinary
user's time restriction.

The administrator cancellation status scope is currently treated as `Pending`
and `Approved`, but requires confirmation because the requirement does not
explicitly define the administrator's permitted status scope.

Cancellation changes the booking status to `Cancelled`. The booking record is
retained in the database.

A cancelled booking cannot be restored or resubmitted.
A new booking record must be created instead.

## 6. Entity Relationships

The database contains the following relationships:

| Relationship                    | Cardinality | Description                                           |
| ------------------------------- | ----------- | ----------------------------------------------------- |
| User -> Booking                 | One-to-Many | A user can create multiple bookings                   |
| Facility -> Booking             | One-to-Many | A facility can have multiple bookings                 |
| User -> Booking (`reviewed_by`) | One-to-Many | A user or system account can review multiple bookings |

The Booking entity contains two foreign keys referencing the User entity:

- `user_id`: Identifies the booking owner.
- `reviewed_by`: Identifies the latest reviewer.

`reviewed_by` is nullable because bookings awaiting review do not yet have a
reviewer.

## 7. Data Integrity Considerations

The following integrity rules must be enforced by the database or backend:

- Every Booking must reference an existing User.
- Every Booking must reference an existing Facility.
- A Booking must have a valid time interval.
- A Booking must have a valid status.
- A Student cannot have administrator privileges.
- A System account cannot own a Booking.
- A System account cannot be used for ordinary authentication.
- A Booking must not conflict with another occupied booking for the same
  Facility.

## 8. Open Questions and Deferred Decisions

The following decisions remain open or deferred:

| Topic                                  | Current Position                           | Status        |
| -------------------------------------- | ------------------------------------------ | ------------- |
| Administrator cancellation scope       | Assumed to cover Pending and Approved only | Open Question |
| Booking operation history              | May introduce `BookingLog` later           | Deferred      |
| Actual booking attendance verification | Not included in current scope              | Deferred      |
| Database constraints                   | To be specified                            | Pending       |
| Foreign key deletion behavior          | To be specified                            | Pending       |
| Database migration strategy            | To be determined during implementation     | Deferred      |

## 9. Scope of Future Revisions

The remaining database design work:

- [x] Exact data types for all attributes.
- [x] Nullability and uniqueness constraints.
- [ ] CHECK constraints and other integrity rules.
- [ ] Foreign key update and deletion behavior.
- [ ] Final Entity Relationship Diagram (ERD).

The resulting design will serve as the reference for implementing the database
models using SQLAlchemy.
