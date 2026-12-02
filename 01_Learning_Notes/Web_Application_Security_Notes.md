# Web Application Security – Learning Notes

## 1. How a web application works
A web application commonly has:
- **Client:** browser or mobile app used by a person.
- **Server:** receives requests, applies application logic and returns responses.
- **Database:** stores information such as user profiles or orders.
- **Network:** carries HTTP or HTTPS traffic between client and server.

### HTTP request/response lifecycle
1. A user enters a URL or clicks a link.
2. The browser sends an HTTP request.
3. The server receives and validates the request.
4. Application logic may read or update a database.
5. The server sends an HTTP response.
6. The browser displays the returned content.

Common request parts: method (GET/POST), path, headers and optional body. Common response parts: status code, headers and body.

### Common HTTP methods
| Method | Typical purpose |
|---|---|
| GET | Retrieve a resource |
| POST | Submit data or request an action |
| PUT/PATCH | Update a resource |
| DELETE | Delete a resource |

### Common status codes
- `200 OK` – request succeeded.
- `201 Created` – resource created.
- `400 Bad Request` – request is invalid.
- `401 Unauthorized` – authentication is required or failed.
- `403 Forbidden` – request is understood but access is not allowed.
- `404 Not Found` – resource was not found.
- `500 Internal Server Error` – unexpected server-side error.

## 2. Cookies and sessions
- A **cookie** is a small piece of data stored by the browser and sent with matching requests.
- A **session** is server-side state associated with a user or browser.
- A session identifier may be stored in a cookie. It should be unpredictable and protected.

Useful cookie protections:
- `HttpOnly`: prevents ordinary client-side JavaScript from reading the cookie.
- `Secure`: sends the cookie only over HTTPS.
- `SameSite`: helps reduce some cross-site request risks.
- Set appropriate expiration and scope; do not store passwords in cookies.

## 3. Authentication and authorization
- **Authentication:** verifies who a user is (for example, password plus a second factor).
- **Authorization:** decides what an authenticated user is allowed to do.
- Use strong password hashing (Argon2id, bcrypt or scrypt), not plaintext or reversible encryption.
- Apply least privilege and check permissions on every protected server-side action.
- Avoid revealing whether a username or password was the incorrect part of a login.

## 4. Input validation and output encoding
- Validate data on the server, even if the browser also validates it.
- Prefer allowlists and clear length/type limits.
- Use parameterized database queries rather than string concatenation.
- Encode output for its context. HTML escaping helps prevent user input from being interpreted as markup or script.

## 5. Secure coding checklist
- Keep frameworks and dependencies updated.
- Use HTTPS in deployed environments.
- Store secrets outside source code.
- Use secure session settings.
- Apply authorization checks on the server.
- Log security-relevant events without logging passwords, tokens or sensitive personal data.
- Return safe error messages; keep technical details in protected logs.
- Back up data and test recovery.
- Review code and dependencies before release.

## 6. Security testing workflow
1. **Scope:** identify the system you own or are explicitly authorized to test.
2. **Identify:** understand the feature, data flow and trust boundaries.
3. **Test:** use safe, non-destructive checks in a sandbox.
4. **Fix:** apply a secure coding control.
5. **Retest:** verify the issue is resolved and normal functionality still works.
6. **Document:** record evidence, impact, severity, fix and retest result.

## 7. Key terms
- **Vulnerability:** a weakness that could be exploited.
- **Threat:** a possible cause of harm.
- **Risk:** combination of likelihood and impact.
- **Exploit:** a method used to take advantage of a vulnerability.
- **Mitigation:** a measure that reduces likelihood or impact.
- **Sandbox:** isolated environment used for safe testing.
