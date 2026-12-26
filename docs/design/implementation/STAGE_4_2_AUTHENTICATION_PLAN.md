# Stage 4.2 - Authentication & Users: Design and Plan

**Related:** RRMS-SEC-001 (security), RRMS-API-001 (API), RRMS-UI-001 (UI), SRS FR-AUTH-001 to FR-AUTH-008

## Goal

Administrators and employees can sign in securely, and administrators can manage who has access. Later stages (products, sales, payments) rely on this to know who is acting and what they may do.

**Not included:** customer accounts, social login, MFA, password-reset emails, permissions finer than the two roles.

## Approach

Server-managed sessions stored in PostgreSQL, as chosen in RRMS-SEC-001 section 3. Alternatives considered:

- **Tokens held by the browser (JWT):** no session table, but signing someone out immediately is harder.
- **Sessions in Redis:** faster lookups, but another service to run for a handful of users.

## Decisions

| Topic | Decision |
|---|---|
| Login identifier | Email. This is the `login` field in the physical database design. |
| Password hashing | Argon2id |
| Password rule | 10 to 128 characters, no forced symbols |
| Session lifetime | 12 hours unused, 7 days at most |
| Failed logins | After 5 wrong passwords, a short wait; never a permanent lock |
| Forgotten password | An administrator sets a new one |
| Deactivation | Ends that user's sessions immediately |
| Last administrator | The last active administrator cannot be deactivated |
| First administrator | Created once with a command, not through the website |

## Steps

Each step is reviewed before the next one starts.

- [x] **1. Tidy up.** Automatic user timestamps, correct example database port, no generated files in Git, tests on a real PostgreSQL database locally and in CI.
- [x] **2. Passwords and first administrator.** Hash and verify passwords; command to create the first administrator. Emails are stored in lowercase so `Ali@x.com` and `ali@x.com` are one account.
- [ ] **3. Login and logout.** Sessions table; `/api/v1/auth/login`, `/logout`, `/me`; CSRF protection; failed-login wait.
- [ ] **4. Permissions.** Administrator-only `/api/v1/users` endpoints; activate and deactivate; last-administrator rule.
- [ ] **5. Screens.** Login page, signed-in shell, Users page.
