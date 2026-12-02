# OWASP Top 10 – Study Overview

The OWASP Top 10 is an awareness document describing important web application security risk categories. This overview follows the **OWASP Top 10: 2021** category names; check the official OWASP project page for the latest edition before final submission.

| Category | Meaning | Common defensive approach |
|---|---|---|
| A01 Broken Access Control | Users can act outside their permissions | Deny by default; enforce server-side authorization on every request |
| A02 Cryptographic Failures | Sensitive data is exposed due to weak or missing cryptography | Use modern TLS; encrypt sensitive data appropriately; manage keys safely |
| A03 Injection | Untrusted input changes the meaning of a command or query | Parameterized queries; safe APIs; validation; avoid dynamic command construction |
| A04 Insecure Design | Security controls are missing from the design | Threat modeling; abuse-case analysis; secure design requirements |
| A05 Security Misconfiguration | Unsafe defaults or configuration errors | Harden configurations; remove defaults; update software; use secure headers |
| A06 Vulnerable and Outdated Components | Components have known weaknesses or are unsupported | Inventory dependencies; patch; remove unused components |
| A07 Identification and Authentication Failures | Identity or session controls are weak | Strong password hashing; MFA; safe session lifecycle; rate limiting |
| A08 Software and Data Integrity Failures | Code or data is trusted without integrity verification | Verify updates and artifacts; protect CI/CD pipelines; review deserialization |
| A09 Security Logging and Monitoring Failures | Events are not adequately recorded or monitored | Log relevant events; protect logs; alert and investigate |
| A10 Server-Side Request Forgery (SSRF) | Server makes requests to unintended destinations | Restrict outbound requests; validate destinations; segment networks |

## Analysis worksheet
For each category, complete:
1. What asset could be affected?
2. What is the trust boundary?
3. What weakness could cause the risk?
4. What safe test can be performed in an authorized sandbox?
5. What control prevents or reduces the risk?
6. What evidence would demonstrate the control works?

## Important note
Do not claim that a category was found in the lab unless you actually tested it and recorded evidence. The sample application is a small secure-by-example exercise, not a full OWASP compliance assessment.
