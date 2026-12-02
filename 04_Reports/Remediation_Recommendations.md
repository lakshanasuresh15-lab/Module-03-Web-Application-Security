# Remediation Recommendations

The following are recommendations for a production web application. They are not claims that every control is implemented in the sample lab.

| Priority | Recommendation | Why it matters |
|---|---|---|
| High | Enforce authorization on every server-side action | Prevents users from accessing another user's resources |
| High | Use parameterized queries or safe ORM methods | Reduces injection risk |
| High | Hash passwords with Argon2id, bcrypt or scrypt | Protects stored credentials if a database is exposed |
| High | Use HTTPS and secure session cookies | Protects data in transit and session identifiers |
| High | Add CSRF protection to state-changing forms | Helps prevent unwanted cross-site actions |
| Medium | Apply context-aware output encoding | Reduces cross-site scripting risk |
| Medium | Add rate limiting to login and sensitive endpoints | Makes automated abuse harder |
| Medium | Add security headers and a secure production configuration | Reduces browser-side and configuration risks |
| Medium | Keep dependencies patched and review dependency alerts | Reduces known component vulnerabilities |
| Medium | Log security events and monitor suspicious patterns | Supports detection and incident response |
| Medium | Store secrets in environment-based secret management | Avoids exposing credentials in source control |

## Retest plan
After each fix:
1. Repeat the original safe test.
2. Confirm the expected secure behavior.
3. Check that normal application functionality still works.
4. Save dated evidence.
5. Update the finding status.
