# Module 03 – Demo Walkthrough

## Suggested 3–5 minute presentation

**1. Introduction (30 seconds)**  
"Hello, this is my Module 03 project on Web Application Security. The objective is to understand how web applications communicate and how secure coding practices reduce common risks."

**2. Explain the request/response flow (45 seconds)**  
"The browser sends an HTTP request to the server. The server validates the input, processes the request, may interact with a database, and returns an HTTP response."

**3. Show the local application (60 seconds)**  
"Here is my local Flask application. It stores only dummy notes and runs on 127.0.0.1."

**4. Explain security controls (60 seconds)**  
"The application uses a parameterized SQL query, server-side input validation, and template auto-escaping. These controls help reduce injection and unsafe output risks."

**5. Explain limitations and improvements (45 seconds)**  
"This is a small educational lab, not a full security audit. A production application would also need authentication, authorization, CSRF protection, HTTPS, secure session settings, logging, and dependency maintenance."

**6. Conclusion (20 seconds)**  
"This module helped me understand the importance of identifying risks, applying secure coding practices, retesting, and documenting results."

## Demo checklist
- [ ] App starts successfully on localhost
- [ ] Home page is visible
- [ ] Add a normal dummy note
- [ ] Show empty-input validation
- [ ] Show length validation
- [ ] Point out parameterized query in `app.py`
- [ ] Point out template auto-escaping in `index.html`
- [ ] Explain three production recommendations
- [ ] State scope and limitations honestly
