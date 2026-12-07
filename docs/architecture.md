# System Architecture

## 1. Overview

SpaceSync adopts a layered monolithic architecture with separate frontend and
backend applications.

The system is organized into three logical tiers: Presentation, Application, and
Data. Each tier has distinct responsibilities to maintain separation of concerns
and simplify future development.

## 2. Architectural Style

SpaceSync adopts **Monolithic Architecture** for its backend.

The frontend and backend are developed as independent applications with distinct
responsibilities.

The backend is organized into logically separated modules, each responsible for
specific application functionalities.

These modules are maintained within a single application and share the same
deployment lifecycle rather than being deployed as independent services.

This approach keeps the system relatively simple to develop, test, and maintain
within the scope of the project.

## 3. Architectural Pattern

SpaceSync follows the **Three-Tier Architecture** pattern.

The three tiers are:

- **Presentation Tier:** Handles user interaction and presentation through the
  frontend application.
- **Application Tier:** Handles business logic and application operations,
  including booking management, approval, and conflict detection.
- **Data Tier:** Handles data access and persistence through the database.

The three tiers represent logical separation of responsibilities and do not
necessarily require separate physical deployment environments.

## 4. System Components

The system consists of three main components:

### 4.1 Frontend

The frontend is an independent application responsible for the presentation and
user interaction.

It provides the web interface through which students and staff interact with
SpaceSync.

The interface provides additional administrative functionality to staff members
with administrator permissions.

### 4.2 Backend

The backend is an independent monolithic application responsible for processing
requests and enforcing application business rules.

Its responsibilities include:

- User authentication
- Facility availability
- Booking management
- Booking approval
- Booking conflict detection

### 4.3 Database

The database provides persistent storage for application data, including user
accounts, facilities, and booking records.

The backend is responsible for accessing and managing persistent data.

## 5. Component Communication

The frontend and backend communicate through a **RESTful API over HTTP**.

The backend exposes API endpoints for frontend operations and returns data in
**JSON** format.

The frontend processes the returned data and renders the corresponding user
interface.

This separation allows the frontend and backend to be developed and maintained
independently.

## 6. Technology Stack

The specific programming languages, frameworks, and database technologies have
not yet been determined.

Technology choices will be documented as the architecture is further refined.
