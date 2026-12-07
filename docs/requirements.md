# Requirements Specification

## 1. Introduction

### 1.1 Purpose

This document defines the initial requirements baseline for SpaceSync, a web-
based campus facility booking system.

It identifies the system's intended purpose, target users, scope, and functional
requirements based on the initial project proposal.

### 1.2 Project Overview

SpaceSync aims to simplify the process of booking campus facilities for students
and staff.

The system provides a centralized platform for checking facility availability,
booking available time slots, and managing reservations.

It also aims to reduce scheduling difficulties and prevent double bookings that
may occur with manual scheduling.

## 2. Project Scope

### 2.1 In Scope

The initial project scope includes:

- Checking the availability of campus facilities.
- Booking available facility time slots.
- Managing existing bookings.
- Cancelling bookings.
- Supporting booking approval requests.
- Requiring approval for library discussion room and laboratory bookings.
- Preventing double bookings.

### 2.2 Target Facilities

The proposed system may support the following campus facilities:

- Library discussion rooms
- Laboratories
- Sports facilities

The final list of supported facilities has not yet been determined.

## 3. Target Users

The system is intended for the following users:

- **Students:** Individuals who need to access and book campus facilities.
- **Staff:** University personnel who need to access and book campus facilities.
- **Administrators:** Staff members with additional permissions to manage
  bookings and approve booking requests.

All users shall have an identifiable account to access the system's user-
specific features.

The distinction between teaching staff and other university staff has not yet
been determined.

## 4. Functional Requirements

### FR-01: Facility Availability

The system shall allow users to check the availability of campus facilities.

### FR-02: Facility Booking

The system shall allow users to book available facility time slots.

Booking start and end times shall be selectable in 30-minute increments,
allowing bookings to start and end only on the hour or half-hour.

Booking requests must be submitted at least one hour before the requested
booking start time.

### FR-03: Booking Management

The system shall allow users to view their own bookings.

Once a booking request has been submitted, its details shall not be modifiable.

### FR-04: Booking Cancellation

The system shall allow users to cancel their own pending or approved bookings at
least one hour before the scheduled booking start time.

Administrators shall be authorized to cancel bookings submitted by any user at
any time.

### FR-05: Booking Approval

The system shall require approval for bookings involving library discussion
rooms and laboratories.

Only staff members with administrator permissions shall be authorized to approve
booking requests.

Bookings involving sports facilities shall be automatically approved without
requiring administrative approval.

### FR-06: Double Booking Prevention

The system shall prevent multiple users from booking the same facility during
overlapping time slots.

Two bookings shall be considered conflicting if their time intervals overlap.

Pending and approved bookings shall both be considered occupied time slots when
checking for booking conflicts.

Rejected and cancelled bookings shall not occupy facility time slots.

### FR-07: User Authentication

The system shall authenticate users before allowing access to user-specific
features and booking operations.

The intended authentication mechanism is integration with the university's
existing Single Sign-On (SSO) service.

For this project, a local database shall be used to simulate the SSO
authentication process.

## 5. Non-Functional Requirements

No explicit non-functional requirements have been specified in the initial
project proposal.

This section will be updated when additional requirements are identified and
agreed upon.

## 6. Constraints and Assumptions

### 6.1 Known Constraints

- The system shall be developed as a web-based application.
- The project will follow Agile development practices and DevOps principles.
- The project will not integrate with an actual university SSO service. Instead,
  a local database will be used to simulate the authentication process.

### 6.2 Assumptions

No additional assumptions have been established at this stage.

## 7. Open Questions

The following matters require further clarification:

- Should teaching staff be represented as a separate user role, or treated as
  part of the general staff category?
- How should developer privileges be defined and assigned?
- Should developers be required to have a staff identity, or should developer
  privileges be independent of user identity?
