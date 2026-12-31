# Authentication Testing Plan

This document focuses on testing the existing authentication module.
The document may evolve as the module develops.

## 1. Login Test Cases

This section covers test cases for the `login()` route handler in
`src/spacesync/authentication/routes.py`.

| ID      | Testing Scenario                                             | Expected Result                                                                                                                  | Priority |
| ------- | ------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------- | -------- |
| AUTH-01 | Login a valid `Student` account with correct password        | Login successful, an authenticated session is established, return `{"message": "Login successful"}`, HTTP status `200 OK`        | P0       |
| AUTH-02 | Login a valid `Staff` account with correct password          | Login successful, an authenticated session is established, return `{"message": "Login successful"}`, HTTP status `200 OK`        | P0       |
| AUTH-03 | Login a valid `Student` account with wrong password          | Login denied, no authenticated session is established, return `{"error": "Invalid credentials"}`, HTTP status `401 Unauthorized` | P0       |
| AUTH-04 | Login with a non-existing `login_id` (test_student_02)       | Login denied, no authenticated session is established, return `{"error": "Invalid credentials"}`, HTTP status `401 Unauthorized` | P0       |
| AUTH-05 | Attempt to log in a `System` account with non-empty password | Login denied, no authenticated session is established, return `{"error": "Invalid credentials"}`, HTTP status `401 Unauthorized` | P0       |

## 2. Logout Test Cases

This section covers test cases for the `logout()` route handler in
`src/spacesync/authentication/routes.py`.

| ID      | Testing Scenario                     | Expected Result                                          | Priority |
| ------- | ------------------------------------ | -------------------------------------------------------- | -------- |
| AUTH-06 | Logout from an authenticated session | Logout successful, session is cleared, HTTP status `204` | P0       |

## 3. Test User Fixtures

| user_id | login_id        | password (plaintext) | display_name    | user_type | is_admin |
| ------- | --------------- | -------------------- | --------------- | --------- | -------- |
| 0       | system          | NULL                 | System          | System    | False    |
| 1       | test_student_01 | student-01-password  | Test_Student_01 | Student   | False    |
| 2       | test_staff_01   | staff-01-password    | Test_Staff_01   | Staff     | False    |

Test fixtures shall use `werkzeug.security.generate_password_hash()` to generate
password hashes for accounts that require password authentication.
