# Product Backlog

## 1. Overview

This document defines the initial Product Backlog for SpaceSync.

The Product Backlog translates the requirements identified in the Requirements
Specification into manageable development items.

It will evolve throughout the project as requirements are refined, new needs are
identified, and feedback is received.

## 2. Product Backlog Items

### EP-01: User Authentication

#### PB-01: User Login

As a user, I want to authenticate myself so that I can access the system's user-
specific features.

Acceptance Criteria:

- Users must authenticate before accessing user-specific features and booking
  operations.
- The system must identify authenticated users.
- The authentication process shall use a local database to simulate university
  SSO.

### EP-02: Facility Availability

#### PB-02: View Facility Availability

As a user, I want to check the availability of campus facilities so that I can
find suitable booking time slots.

Acceptance Criteria:

- Users can view available facilities for their selected time slots.
- The system must account for existing bookings when determining availability.
- Pending and approved bookings must be considered occupied time slots.

### EP-03: Facility Booking

#### PB-03: Create Booking

As a user, I want to book an available facility time slot so that I can reserve
it for my intended use.

Acceptance Criteria:

- Users can select a facility and an available time slot.
- Booking start and end times must be selectable in 30-minute increments.
- Booking requests must be submitted at least one hour before the requested
  start time.
- The system must prevent bookings that conflict with existing pending or
  approved bookings.
- Library discussion room and laboratory bookings must enter the pending
  approval process.
- Sports facility bookings must be automatically approved.

### EP-04: Booking Management

#### PB-04: View Own Bookings

As a user, I want to view my own bookings so that I can keep track of my
reservations.

Acceptance Criteria:

- Users can view their own booking records.
- Users must not be able to view or manage another user's bookings through
  regular user access.

#### PB-05: Cancel Booking

As a user, I want to cancel my own bookings so that I can release time slots
that I no longer need.

Acceptance Criteria:

- Users can cancel their own pending or approved bookings at least one hour
  before the scheduled start time.
- Administrators can cancel bookings submitted by any user at any time.
- Cancelled bookings must no longer occupy facility time slots.

### EP-05: Booking Approval

#### PB-06: Review Booking Requests

As an administrator, I want to review pending booking requests so that I can
manage facility reservations.

Acceptance Criteria:

- Only pending booking requests shall be available for approval or rejection.
- Administrators can view pending booking requests.
- Only staff members with administrator permissions can perform approval
  actions.

#### PB-07: Approve Booking

As an administrator, I want to approve pending booking requests so that users
can reserve facilities requiring approval.

Acceptance Criteria:

- Administrators can approve pending booking requests.
- Approved bookings must occupy their corresponding facility time slots.

#### PB-08: Reject Booking

As an administrator, I want to reject pending booking requests so that
unsuitable reservations are not accepted.

Acceptance Criteria:

- Administrators can reject pending booking requests.
- Rejected bookings must no longer occupy facility time slots.

## 3. Backlog Refinement

The Product Backlog will be reviewed and refined throughout development.

Backlog items may be divided into smaller tasks, reprioritized, or expanded when
additional requirements are identified.

Unresolved matters from the Requirements Specification will be clarified before
implementing the affected functionality.

## 4. Unresolved Items

The following matters may affect future backlog refinement:

- The precise definition of developer privileges and their relationship with
  user identities.
- Whether teaching staff should be represented separately from general staff.
