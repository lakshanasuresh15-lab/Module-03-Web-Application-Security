# Practical Lab Tasks

## Objective
Review a small local web application and identify the secure coding controls used to reduce common risks.

## Before you start
- Use only this sample application on `127.0.0.1`.
- Use dummy notes; do not enter real personal information.
- Do not expose the development server to a public network.

## Task 1 – Run the application
Follow the Windows steps in the repository README. Confirm the home page loads.

## Task 2 – Review SQL query handling
1. Open `app.py`.
2. Find the `INSERT INTO notes` statement.
3. Explain why the SQL uses a `?` placeholder and passes the value separately.
4. In your own words, compare parameterized queries with building SQL by joining user input into a query string.

**Record:** What line or code section did you review? What security benefit does it provide?

## Task 3 – Review output handling
1. Open `templates/index.html`.
2. Find where `note.title` is displayed.
3. Explain how template auto-escaping helps treat user-entered text as text rather than active HTML.

**Record:** What behavior did you observe when saving ordinary text containing angle-bracket characters? Do not use this exercise against any external website.

## Task 4 – Review input validation
1. Try submitting an empty note.
2. Try submitting a note longer than 100 characters.
3. Record the application's response.
4. Explain why server-side validation is important even when an HTML field has `required` and `maxlength`.

## Task 5 – Recommend further protections
This is a learning sample, not a production-ready application. Recommend at least three improvements for a real deployment, such as CSRF protection, authentication and authorization, secure deployment configuration, security headers, rate limiting, and structured security logging.

## Evidence checklist
- [ ] Screenshot of the local home page
- [ ] Screenshot or notes showing empty input validation
- [ ] Screenshot or notes showing length validation
- [ ] Explanation of parameterized query
- [ ] Explanation of output auto-escaping
- [ ] Three additional recommendations

## Conclusion
Write 4–6 sentences describing what you learned, what you verified, and what you would improve before production use.
